#!/usr/bin/env python3
"""Stitch clips into one finished 9:16 video.

Usage:
  python3 tools/stitch.py <output.mp4> <clip1.mp4> <clip2.mp4> [clip3.mp4 ...]

- Scales/crops every clip to 720x1280 at 24 fps.
- Keeps each clip's own audio. A silent clip (e.g. Kling) gets the first
  clip's ambient sound under it at 60% volume so there's no dead air.
"""
import subprocess
import sys


def has_audio(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                        "stream=index", "-of", "csv=p=0", path], capture_output=True, text=True)
    return bool(r.stdout.strip())


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    out, clips = sys.argv[1], sys.argv[2:]
    ambient = next((i for i, c in enumerate(clips) if has_audio(c)), None)
    args, parts = ["ffmpeg", "-y", "-loglevel", "error"], []
    for c in clips:
        args += ["-i", c]
    for i, c in enumerate(clips):
        d = duration(c)
        parts.append(f"[{i}:v]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,"
                     f"fps=24,setsar=1,trim=duration={d:.3f},setpts=PTS-STARTPTS[v{i}]")
        if has_audio(c):
            parts.append(f"[{i}:a]aresample=44100,atrim=duration={d:.3f},asetpts=PTS-STARTPTS[a{i}]")
        elif ambient is not None:
            parts.append(f"[{ambient}:a]aresample=44100,atrim=duration={d:.3f},"
                         f"asetpts=PTS-STARTPTS,volume=0.6[a{i}]")
        else:
            parts.append(f"anullsrc=r=44100:cl=stereo,atrim=duration={d:.3f}[a{i}]")
    seq = "".join(f"[v{i}][a{i}]" for i in range(len(clips)))
    parts.append(f"{seq}concat=n={len(clips)}:v=1:a=1[v][a]")
    args += ["-filter_complex", ";".join(parts), "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
             "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    print(f"{out}: {duration(out):.2f}s")


if __name__ == "__main__":
    main()
