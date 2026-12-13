#!/usr/bin/env python3
"""Cut the user's own text hook (real TikTok/IG font + Apple emojis) out of a posted reel as a transparent PNG.
Pick 8-12 timestamps WHILE the text is on screen, spread across DIFFERENT cuts (the background must change,
the text must not). Text = pixels that stay constant across them.
Usage: python3 text_plate.py <video.mp4> <out.png> <t1,t2,t3,...> [y0 y1]
  y0 y1 = rows (of 1920) where the text sits, default 150 700.
Check: composite the PNG on green + magenta and look at it full size (emojis and small marks kept, no background)."""
import subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage
video, out = sys.argv[1], sys.argv[2]
ts = [float(x) for x in sys.argv[3].split(',')]
y0, y1 = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (150, 700)
fr = []
for t in ts:
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(t), '-i', video, '-frames:v', '1', '-vf', 'scale=1080:1920',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
    fr.append(np.frombuffer(r.stdout, np.uint8).reshape(1920, 1080, 3).astype(np.float32))
a = np.stack(fr); med = np.median(a, 0); rng = (a.max(0) - a.min(0)).max(-1)
m = (rng < 40).astype(np.float32); m[:y0] = 0; m[y1:] = 0
lab, n = ndimage.label(ndimage.binary_dilation(m > 0, iterations=6))
sizes = ndimage.sum(m, lab, range(1, n + 1)); big = [i + 1 for i, s in enumerate(sizes) if s > 3000]
ys = np.where(np.isin(lab, big))[0]; ty0, ty1 = ys.min() - 10, ys.max() + 10
objs = ndimage.find_objects(lab)
# small parts (emojis, an "X", punctuation) are kept when they sit inside the text rows
keep = big + [i + 1 for i, s in enumerate(sizes) if 150 < s <= 3000 and objs[i][0].start >= ty0 and objs[i][0].stop <= ty1]
m = m * np.isin(lab, keep)
m = ndimage.gaussian_filter(ndimage.binary_closing(m > 0, iterations=1).astype(np.float32), 0.6)
Image.fromarray(np.dstack([med, m * 255]).clip(0, 255).astype(np.uint8), 'RGBA').save(out)
ys, xs = np.where(m > 0.5); print(out, 'bbox', xs.min(), ys.min(), xs.max(), ys.max())
