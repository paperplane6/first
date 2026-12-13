#!/usr/bin/env python3
"""Map every frame of a posted/competitor edit back to the source clip + time it came from.
Shows the exact cuts, jump cuts (skipped source time) and speed-ups of an edit.
Usage: python3 frame_map.py <clips_dir> <video.mp4> [more videos...]
Output per video: out <t0>-<t1>  <clip>  in <s0>-<s1>  err<n>
  - out span longer/shorter than in span = speed change (in/out = speed factor)
  - same clip, later in-time after a gap = jump cut
  - high err (>~400) = no matching clip (competitor footage, text-heavy or new shot)
For a competitor video with no source clips, use teardown.py cut frames instead; this is for OUR edits."""
import subprocess, sys, glob, os
import numpy as np
FPS = 30
def frames(path):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vf', f'fps={FPS},scale=36:64,format=gray',
                        '-f', 'rawvideo', '-'], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8).reshape(-1, 64, 36).astype(np.float32)
    return a[:, 22:54, :]   # middle band only: skips the text hook area and bottom captions
C = sys.argv[1]
srcs = [f for f in sorted(glob.glob(os.path.join(C, '*.mp4'))) if 'FULL' not in f]
cache = {os.path.basename(s): frames(s) for s in srcs}
for vid in sys.argv[2:]:
    tf = frames(vid); prev = None; segs = []
    for i, f in enumerate(tf):
        best = (1e18, None, 0)
        for n, c in cache.items():
            d = ((c - f) ** 2).mean(axis=(1, 2)); j = int(d.argmin())
            if d[j] < best[0]: best = (d[j], n, j)
        e, n, j = best
        if prev and n == prev[1] and 0 <= j - prev[2] <= 3: segs[-1][3] = j; segs[-1][4] = i
        else: segs.append([i, n, j, j, i, e])
        prev = (e, n, j)
    print('==', os.path.basename(vid))
    for s in segs:
        if s[4] - s[0] < 2: continue
        print(f"  out {s[0]/FPS:5.2f}-{(s[4]+1)/FPS:5.2f}  {s[1]:45s} in {s[2]/FPS:5.2f}-{(s[3]+1)/FPS:5.2f} err{s[5]:.0f}")
