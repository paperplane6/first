#!/usr/bin/env bash
# Add a free, locally generated filmer voice line to a finished video (no credits).
# Usage: tools/add_voice_line.sh <in.mp4> <out.mp4> "<line>" <start_seconds> [voice]
# Needs: pip install piper-tts; voice from huggingface.co/rhasspy/piper-voices (default en_US-ryan-high).
set -euo pipefail
IN=$1; OUT=$2; LINE=$3; START=$4; VOICE=${5:-en_US-ryan-high}
VDIR=${VOICE_DIR:-/tmp/piper-voices}; mkdir -p "$VDIR"
if [ ! -f "$VDIR/$VOICE.onnx" ]; then
  P=$(echo "$VOICE" | sed -E 's/^(en)_(US)-([a-z]+)-([a-z]+)$/en\/en_US\/\3\/\4/')
  curl -sSL -o "$VDIR/$VOICE.onnx" "https://huggingface.co/rhasspy/piper-voices/resolve/main/$P/$VOICE.onnx"
  curl -sSL -o "$VDIR/$VOICE.onnx.json" "https://huggingface.co/rhasspy/piper-voices/resolve/main/$P/$VOICE.onnx.json"
fi
TMP=$(mktemp -d); echo "$LINE" | python3 -m piper -m "$VDIR/$VOICE.onnx" -f "$TMP/line.wav" --length-scale 0.95 2>/dev/null
MS=$(python3 -c "print(int(float('$START')*1000))")
ffmpeg -loglevel error -y -i "$IN" -i "$TMP/line.wav" -filter_complex "[1:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=140,lowpass=f=7500,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,aecho=0.8:0.5:35:0.12,volume=3.4,alimiter=limit=0.9,adelay=${MS}|${MS},apad,asplit=2[sc][vo];[0:a]aresample=44100,aformat=channel_layouts=stereo[bg];[bg][sc]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[bgd];[bgd][vo]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k "$OUT"
rm -rf "$TMP"; echo "$OUT"
