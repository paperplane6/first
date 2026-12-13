#!/usr/bin/env python3
"""Competitor video teardown prep.

Usage:
  python3 tools/teardown.py <instagram/tiktok URL or local video file> <out_dir> [--fps 2]

Produces in <out_dir>:
  video.mp4        the video WITH its audio track (forced best video + best audio)
  info.txt         duration, resolution, whether audio exists, caption/description
  transcript.txt   every spoken line with timestamps (Whisper), or a note if silent
  frames/          frames every 1/fps seconds, named by timestamp (f_002.50s.jpg)
  scenes/          one frame at each hard cut (scene change), named by timestamp
"""
import json
import os
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def fetch(src, out_dir):
    dst = os.path.join(out_dir, "video.mp4")
    if os.path.isfile(src):
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-c", "copy", dst])
        return dst, {}
    # Always merge best video + best audio so the sound is never dropped.
    r = run([
        "yt-dlp", "-f", "bv*+ba/b", "--merge-output-format", "mp4",
        "--write-info-json", "-o", os.path.join(out_dir, "video.%(ext)s"), src,
    ])
    if r.returncode != 0:
        sys.exit("DOWNLOAD FAILED:\n" + r.stderr[-2000:])
    meta = {}
    info_path = os.path.join(out_dir, "video.info.json")
    if os.path.exists(info_path):
        with open(info_path) as f:
            meta = json.load(f)
    return dst, meta


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path])
    return json.loads(r.stdout)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, out_dir = sys.argv[1], sys.argv[2]
    fps = float(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 2.0
    os.makedirs(os.path.join(out_dir, "frames"), exist_ok=True)
    os.makedirs(os.path.join(out_dir, "scenes"), exist_ok=True)

    video, meta = fetch(src, out_dir)
    p = probe(video)
    streams = p.get("streams", [])
    v = next((s for s in streams if s["codec_type"] == "video"), {})
    has_audio = any(s["codec_type"] == "audio" for s in streams)
    duration = float(p["format"].get("duration", 0))

    with open(os.path.join(out_dir, "info.txt"), "w") as f:
        f.write(f"source: {src}\nduration: {duration:.2f}s\n")
        f.write(f"resolution: {v.get('width')}x{v.get('height')}\naudio track: {has_audio}\n")
        for k in ("uploader", "title", "description", "like_count", "comment_count", "view_count"):
            if meta.get(k) is not None:
                f.write(f"{k}: {meta[k]}\n")

    # Frames at a steady rate, renamed to their timestamp.
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-vf", f"fps={fps},scale=540:-2",
         os.path.join(out_dir, "frames", "%04d.jpg")])
    for name in sorted(os.listdir(os.path.join(out_dir, "frames"))):
        if name[0].isdigit():
            t = (int(name[:4]) - 1) / fps
            os.rename(os.path.join(out_dir, "frames", name),
                      os.path.join(out_dir, "frames", f"f_{t:06.2f}s.jpg"))

    # One frame per hard cut.
    r = run(["ffmpeg", "-i", video, "-vf", "select='gt(scene,0.3)',showinfo,scale=540:-2",
             "-vsync", "vfr", os.path.join(out_dir, "scenes", "%03d.jpg")])
    times = [float(l.split("pts_time:")[1].split()[0]) for l in r.stderr.splitlines() if "pts_time:" in l]
    for i, t in enumerate(times, 1):
        old = os.path.join(out_dir, "scenes", f"{i:03d}.jpg")
        if os.path.exists(old):
            os.rename(old, os.path.join(out_dir, "scenes", f"cut_{t:06.2f}s.jpg"))

    # Transcript.
    tpath = os.path.join(out_dir, "transcript.txt")
    if not has_audio:
        with open(tpath, "w") as f:
            f.write("NO AUDIO TRACK in this file. Read on-screen text/captions from frames instead.\n")
    else:
        import numpy as np
        from faster_whisper import WhisperModel
        # Decode audio with ffmpeg (16 kHz mono float) — avoids PyAV version issues.
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", video, "-vn", "-ac", "1",
                              "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
        audio = np.frombuffer(raw, dtype=np.float32)
        model = WhisperModel("small", device="cpu", compute_type="int8")
        segs, lang = model.transcribe(audio, vad_filter=True)
        with open(tpath, "w") as f:
            f.write(f"language: {lang.language}\n")
            any_speech = False
            for s in segs:
                any_speech = True
                f.write(f"[{s.start:05.2f}-{s.end:05.2f}] {s.text.strip()}\n")
            if not any_speech:
                f.write("Audio present but no speech detected (music/ambient only).\n")

    print(open(os.path.join(out_dir, "info.txt")).read())
    print(open(tpath).read())
    print(f"frames: {len(os.listdir(os.path.join(out_dir, 'frames')))}  cuts: {len(times)}")


if __name__ == "__main__":
    main()
