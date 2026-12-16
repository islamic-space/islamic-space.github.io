#!/usr/bin/env bash
# Pipeline Fihi-Ma-Fihi: download -> transcrição -> segmentação.
# Uso: ./run.sh [segment]
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
VENV="$ROOT/.venv"
WORK="$ROOT/tools/fihi-ma-fihi/work"
VIDEO_URL="https://www.youtube.com/watch?v=QesXZ2X_I5s"
AUDIO="$WORK/fihi-ma-fihi.mp3"
JSON="$WORK/fihi-ma-fihi.json"

mkdir -p "$WORK"

if [[ "${1:-all}" == "all" || "${1:-}" == "download" ]]; then
  [[ -f "$AUDIO" ]] || "$VENV/bin/yt-dlp" --js-runtimes node -x --audio-format mp3 \
    --audio-quality 0 -o "$WORK/fihi-ma-fihi.%(ext)s" "$VIDEO_URL"
fi

if [[ "${1:-all}" == "all" || "${1:-}" == "transcribe" ]]; then
  [[ -f "$JSON" ]] || "$VENV/bin/whisper" "$AUDIO" --model medium --language ur \
    --task transcribe --output_format all --output_dir "$WORK" --verbose False
fi

if [[ "${1:-all}" == "all" || "${1:-}" == "segment" ]]; then
  "$VENV/bin/python" "$ROOT/tools/fihi-ma-fihi/segment.py" "$JSON"
fi
