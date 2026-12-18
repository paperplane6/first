#!/usr/bin/env python3
"""Build a ready-to-upload Shopify theme zip for one product.

Usage:
  python3 tools/build_store.py products/<product>/store/store-config.json

Reads the config, copies the reusable base theme (tools/shopify_theme), fills in
colors, fonts, logo, copy, sections and images, validates every JSON file and
section schema, and writes products/<product>/store/<slug>-theme.zip.
Upload it in Shopify admin: Online Store > Themes > Add theme > Upload zip file.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path.cwd()  # run from the repo root so image paths resolve
BASE = Path(__file__).resolve().parent / "shopify_theme"

STATIC_TEMPLATES = {
    "collection": [{"type": "main-collection"}],
    "list-collections": [{"type": "main-list-collections"}],
    "cart": [{"type": "main-cart"}],
    "page": [{"type": "main-page"}],
    "404": [{"type": "main-404"}],
    "search": [{"type": "main-search"}],
    "blog": [{"type": "main-blog"}],
    "article": [{"type": "main-article"}],
    "password": [{"type": "main-password"}],
}


def section_schema(path):
    text = path.read_text()
    m = re.search(r"{%\s*schema\s*%}(.*?){%\s*endschema\s*%}", text, re.S)
    if not m:
        sys.exit(f"Missing schema in {path.name}")
    return json.loads(m.group(1))


def check_value(where, setting, value):
    """Shopify drops a whole template or settings file over one bad value (Theme Check misses these), so check here."""
    kind = setting.get("type")
    if kind in ("select", "radio"):
        opts = [o["value"] for o in setting.get("options", [])]
        if value not in opts:
            sys.exit(f"{where}: '{setting['id']}' = {value!r} is not one of {opts}")
    elif kind == "richtext":
        if not re.match(r"\s*<(p|ul|ol|h[1-6])[\s>]", str(value)):
            sys.exit(f"{where}: '{setting['id']}' is rich text and must start with <p>, <ul>, <ol> or <h1>-<h6>: {value!r}")
    elif kind == "inline_richtext":
        if re.search(r"<(p|div|ul|ol|h[1-6]|br)[\s>/]", str(value)):
            sys.exit(f"{where}: '{setting['id']}' is inline rich text and can't hold block tags: {value!r}")
    elif kind == "url":
        if not re.match(r"(/|https?://|shopify://|mailto:|tel:)", str(value)):
            sys.exit(f"{where}: '{setting['id']}' must be a link starting with /, https:// or shopify://: {value!r}")
    elif kind == "checkbox":
        if not isinstance(value, bool):
            sys.exit(f"{where}: '{setting['id']}' must be true or false: {value!r}")
    elif kind == "range":
        lo, hi = setting["min"], setting["max"]
        if not isinstance(value, (int, float)) or not lo <= value <= hi:
            sys.exit(f"{where}: '{setting['id']}' = {value!r} is outside {lo}..{hi}")


def build_template(entries, schemas, name):
    """entries: [{type, settings?, blocks?: [{type, settings?}]}] -> Shopify JSON template."""
    sections, order, counts = {}, [], {}
    for entry in entries:
        stype = entry["type"]
        if stype not in schemas:
            sys.exit(f"[{name}] unknown section type '{stype}'")
        schema = schemas[stype]
        valid_settings = {s["id"]: s for s in schema.get("settings", []) if "id" in s}
        for key in entry.get("settings", {}):
            if key not in valid_settings:
                sys.exit(f"[{name}] section '{stype}' has no setting '{key}'")
            check_value(f"[{name}] {stype}", valid_settings[key], entry["settings"][key])
        counts[stype] = counts.get(stype, 0) + 1
        sid = stype.replace("-", "_") + (f"_{counts[stype]}" if counts[stype] > 1 else "")
        sec = {"type": stype, "settings": {k: v for k, v in entry.get("settings", {}).items() if v != ""}}
        blocks = entry.get("blocks", [])
        if blocks:
            block_defs = {b["type"]: b for b in schema.get("blocks", [])}
            sec["blocks"], sec["block_order"] = {}, []
            for i, blk in enumerate(blocks, 1):
                btype = blk["type"]
                if btype not in block_defs:
                    sys.exit(f"[{name}] section '{stype}' has no block type '{btype}'")
                bvalid = {s["id"]: s for s in block_defs[btype].get("settings", []) if "id" in s}
                for key in blk.get("settings", {}):
                    if key not in bvalid:
                        sys.exit(f"[{name}] block '{stype}/{btype}' has no setting '{key}'")
                    check_value(f"[{name}] {stype}/{btype}", bvalid[key], blk["settings"][key])
                bid = f"{btype}_{i}"
                sec["blocks"][bid] = {"type": btype, "settings": {k: v for k, v in blk.get("settings", {}).items() if v != ""}}
                sec["block_order"].append(bid)
        sections[sid] = sec
        order.append(sid)
    return {"sections": sections, "order": order}


def apply_text_overrides(theme, overrides):
    """Translate the theme's built-in UI text (cart, quantity, 404 ...) for non-English stores.
    overrides: {"English text": "Translated text"}. Only touches visible text, attribute labels
    and JS strings; section schemas (editor labels) stay as they are."""
    if not overrides:
        return
    pairs = sorted(overrides.items(), key=lambda kv: -len(kv[0]))
    files = [p for d in ("sections", "snippets", "layout") for p in (theme / d).glob("*.liquid")]
    for path in files + [theme / "assets" / "theme.js"]:
        text = path.read_text()
        m = re.search(r"{%-?\s*schema\s*-?%}.*?{%-?\s*endschema\s*-?%}", text, re.S)
        head, schema, tail = (text[:m.start()], m.group(0), text[m.end():]) if m else (text, "", "")
        def tr(s):
            for en, de in pairs:
                e = re.escape(en)
                if path.suffix == ".js":
                    s = s.replace(f"'{en}'", f"'{de}'")
                    continue
                s = re.sub(r"(>|%})(\s*)" + e + r"(\s*)(<|{%)", lambda mm: mm.group(1) + mm.group(2) + de + mm.group(3) + mm.group(4), s)
                s = re.sub(r'((?:aria-label|placeholder|title|alt)=")' + e + '"', lambda mm: mm.group(1) + de + '"', s)
            return s
        new = tr(head) + schema + tr(tail)
        if new != text:
            path.write_text(new)


def to_jpg(src, dst, width=1600):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-vf",
                    f"scale='min({width},iw)':-2", "-q:v", "3", str(dst)], check=True)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    cfg_path = Path(sys.argv[1]).resolve()
    cfg = json.loads(cfg_path.read_text())
    slug = cfg.get("slug") or re.sub(r"[^a-z0-9]+", "-", cfg["theme_name"].lower()).strip("-")
    out_zip = cfg_path.parent / f"{slug}-theme.zip"

    with tempfile.TemporaryDirectory() as tmp:
        theme = Path(tmp) / "theme"
        shutil.copytree(BASE, theme)
        schemas = {p.stem: section_schema(p) for p in (theme / "sections").glob("*.liquid")}

        # Theme name in settings schema
        schema_path = theme / "config" / "settings_schema.json"
        settings_schema = json.loads(schema_path.read_text())
        settings_schema[0]["theme_name"] = cfg["theme_name"]
        schema_path.write_text(json.dumps(settings_schema, indent=2))
        valid_global = {s["id"]: s for grp in settings_schema[1:] for s in grp.get("settings", []) if "id" in s}

        # Translations of built-in UI text + locale strings
        apply_text_overrides(theme, cfg.get("text_overrides", {}))
        # Exact phrases (may contain Liquid) replaced in every template/section/snippet/layout, schemas untouched
        raw = cfg.get("raw_overrides", {})
        if raw:
            for path in [p for d in ("sections", "snippets", "layout", "templates") for p in (theme / d).glob("*.liquid")]:
                text = path.read_text()
                m = re.search(r"{%-?\s*schema\s*-?%}.*?{%-?\s*endschema\s*-?%}", text, re.S)
                head, schema, tail = (text[:m.start()], m.group(0), text[m.end():]) if m else (text, "", "")
                for en, de in raw.items():
                    head, tail = head.replace(en, de), tail.replace(en, de)
                if head + schema + tail != text:
                    path.write_text(head + schema + tail)
        if cfg.get("locale_strings"):
            loc_path = theme / "locales" / "en.default.json"
            loc = json.loads(loc_path.read_text())
            for group, vals in cfg["locale_strings"].items():
                loc.setdefault(group, {}).update(vals)
            loc_path.write_text(json.dumps(loc, indent=2, ensure_ascii=False))

        # Images into assets
        for asset_name, src in cfg.get("images", {}).items():
            src_path = (ROOT / src) if not Path(src).is_absolute() else Path(src)
            if not src_path.exists():
                sys.exit(f"Image not found: {src_path}")
            dst = theme / "assets" / asset_name
            if asset_name.lower().endswith((".jpg", ".jpeg")):
                to_jpg(src_path, dst)
            else:
                shutil.copy(src_path, dst)

        # Global settings + static sections (announcement, header, footer)
        current = {k: v for k, v in cfg.get("settings", {}).items() if v != ""}  # Shopify rejects empty strings
        for key in current:
            if key not in valid_global:
                sys.exit(f"Unknown theme setting '{key}'")
            check_value("theme settings", valid_global[key], current[key])
        static = {}
        for stype, entry in cfg.get("static_sections", {}).items():
            static[stype] = build_template([dict(entry, type=stype)], schemas, stype)["sections"][stype.replace("-", "_")]
        current["sections"] = static
        (theme / "config" / "settings_data.json").write_text(json.dumps({"current": current}, indent=2))

        # Templates
        templates = dict(STATIC_TEMPLATES)
        templates["index"] = cfg["home"]
        templates["product"] = cfg["product_page"]
        templates.update(cfg.get("templates", {}))
        for name, entries in templates.items():
            (theme / "templates" / f"{name}.json").write_text(json.dumps(build_template(entries, schemas, name), indent=2))

        # Validate every JSON file parses
        for p in theme.rglob("*.json"):
            json.loads(p.read_text())

        # Shopify silently rejects sections that break these limits (Theme Check misses them):
        # section/block names <= 25 chars, labels/info <= 70 chars, no "default": "".
        problems = []
        for p in (theme / "sections").glob("*.liquid"):
            m = re.search(r"{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema\s*-?%}", p.read_text(), re.S)
            if not m:
                continue
            sc = json.loads(m.group(1))
            for n in [sc.get("name", "")] + [b.get("name", "") for b in sc.get("blocks", [])]:
                if len(n) > 25:
                    problems.append(f"{p.name}: name over 25 chars: {n!r}")
            for s in sc.get("settings", []) + [x for b in sc.get("blocks", []) for x in b.get("settings", [])]:
                if s.get("default", None) == "":
                    problems.append(f"{p.name}: empty default on {s.get('id')}")
                for k in ("label", "info"):
                    if len(s.get(k, "")) > 70:
                        problems.append(f"{p.name}: {k} over 70 chars on {s.get('id')}")
        if problems:
            sys.exit("Shopify would reject these sections:\n  " + "\n  ".join(problems))

        # Zip (files at the zip root, as Shopify expects)
        if out_zip.exists():
            out_zip.unlink()
        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(theme.rglob("*")):
                if p.is_file():
                    z.write(p, p.relative_to(theme).as_posix())
    shown = out_zip.relative_to(ROOT) if out_zip.is_relative_to(ROOT) else out_zip
    print(f"Built {shown} ({out_zip.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
