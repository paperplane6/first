#!/usr/bin/env python3
"""Build one finished 1080x1920 edit from exact source segments (free, no credits).
Usage: python3 edit_build.py <spec.json>
spec = {
  "clips_dir": "products/<p>/clips",
  "plates_dir": "products/<p>/text-plates",          # optional
  "out": "products/<p>/edits/round1/01_NAME__SOUND-X.mp4",
  "segments": [["clip.mp4", in_s, out_s], ["clip2.mp4", in_s, out_s, speed], ...],
  "hook": "plate_HOOK.png" | null,    # null = NO TEXT (launch edits: the user adds text in the app)
  "hook_end": 11.4,                   # hook disappears (default = cta_t)
  "cta": "plate_CTA.png" | null, "cta_t": 12.0,
  "crop": {"clip.mp4": "crop=992:1764:44:156,"}      # optional: remove white bands etc. before the 9:16 fill
}
Each segment: trimmed, scaled+cropped to fill 9:16, speed via setpts/atempo, 30fps. Silent clips get silence.
The sound is added by the user in the app; the file name says which (SOUND-<outlier> or SOUND-NEW-TEST)."""
import json, subprocess, sys
spec = json.load(open(sys.argv[1]))
C = spec['clips_dir'].rstrip('/') + '/'; TP = spec.get('plates_dir', '').rstrip('/') + '/'
CROP = spec.get('crop', {})
def has_audio(p):
    return bool(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', p],
                               capture_output=True, text=True).stdout.strip())
args = ['ffmpeg', '-nostdin', '-y', '-loglevel', 'error']; parts = []; cat = ''; t = 0
segs = spec['segments']
for i, s in enumerate(segs):
    src, a, b = s[:3]; sp = s[3] if len(s) > 3 else 1.0; d = b - a; od = d / sp; p = C + src
    args += ['-ss', str(a), '-t', str(d), '-i', p]
    parts.append(f"[{i}:v]{CROP.get(src, '')}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,"
                 f"trim=duration={d},setpts=(PTS-STARTPTS)/{sp},fps=30[v{i}]")
    if has_audio(p):
        parts.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={d},asetpts=PTS-STARTPTS,atempo={sp}[a{i}]")
    else:
        parts.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={od}[a{i}]")
    cat += f"[v{i}][a{i}]"; t += od
n = len(segs)
parts.append(f"{cat}concat=n={n}:v=1:a=1[cv][ca]")
hook, cta = spec.get('hook'), spec.get('cta')
cta_t = spec.get('cta_t', 999); hook_end = spec.get('hook_end', cta_t if cta else 999)
last = 'cv'; k = n
if hook:
    args += ['-loop', '1', '-i', TP + hook]
    parts.append(f"[{last}][{k}:v]overlay=shortest=1:enable='lt(t,{hook_end})'[o1]"); last = 'o1'; k += 1
if cta:
    args += ['-loop', '1', '-i', TP + cta]
    parts.append(f"[{last}][{k}:v]overlay=shortest=1:enable='gte(t,{cta_t})'[o2]"); last = 'o2'
args += ['-filter_complex', ';'.join(parts), '-map', f'[{last}]', '-map', '[ca]', '-t', str(t),
         '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30',
         '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', spec['out']]
subprocess.run(args, check=True)
print(spec['out'], round(t, 2), 's')
