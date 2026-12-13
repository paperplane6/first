#!/usr/bin/env python3
"""Dense frames of ONE competitor shot for a beat-by-beat shot card (feeds exact-copy prompts).
Usage: python3 shot_frames.py <video.mp4> <start_s> <end_s> <out.jpg> [fps=5] [crop=w:h:x:y]
Writes a contact sheet (8 per row, each frame labelled with its timestamp) to read the shot 0.2s at a time."""
import subprocess, sys, tempfile, glob, os
from PIL import Image, ImageDraw
v, a, b, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
fps = float(sys.argv[5]) if len(sys.argv) > 5 else 5
crop = f"crop={sys.argv[6]}," if len(sys.argv) > 6 else ""
d = tempfile.mkdtemp()
subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(a), '-t', str(b - a), '-i', v,
                '-vf', f'fps={fps},{crop}scale=270:-2', f'{d}/f_%03d.jpg'], check=True)
fs = sorted(glob.glob(f'{d}/*.jpg')); w, h = Image.open(fs[0]).size; cols = 8
W = Image.new('RGB', (w * cols, (h + 22) * ((len(fs) + cols - 1) // cols)), 'white'); dr = ImageDraw.Draw(W)
for i, f in enumerate(fs):
    x, y = (i % cols) * w, (i // cols) * (h + 22)
    W.paste(Image.open(f), (x, y + 22)); dr.text((x + 4, y + 4), f"{a + i / fps:.2f}s", fill='black')
W.save(out, quality=88); print(out, len(fs), 'frames')
