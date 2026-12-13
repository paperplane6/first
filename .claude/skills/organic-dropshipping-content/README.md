# organic-dropshipping-content (skill)

A portable skill folder: drop it into any project's skills folder (e.g. `.claude/skills/organic-dropshipping-content/`) or upload the zip wherever skills are accepted.

- `SKILL.md`: the entry point with the top rules and per-product pipeline
- `references/`: working rules, video playbook, frames and generation (models, costs, QA), store site, and lessons by product
- `scripts/`: stitch.py, teardown.py, add_voice_line.sh, build_store.py + shopify_theme/, store_preview/
- `templates/`: tracker.md, error-log.md, store-config.example.json

Script dependencies: ffmpeg, python3, yt-dlp + faster-whisper (teardown), piper-tts (voice lines), node with `@shopify/theme-check-node` and `liquidjs` (store preview).
