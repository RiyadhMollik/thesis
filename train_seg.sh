#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   ./train_seg.sh
#   EPOCHS=150 BATCH=8 MODEL=yolov8s-seg.pt ./train_seg.sh
#   PY=python3 ./train_seg.sh

PY="${PY:-python3}"

if ! command -v "$PY" >/dev/null 2>&1; then
  echo "Error: $PY not found."
  exit 1
fi

if ! "$PY" -c "import ultralytics" >/dev/null 2>&1; then
  cat << 'MSG'
Error: ultralytics is not installed for this Python.
Install it first, for example:
  python3 -m pip install ultralytics
Then re-run this script.
MSG
  exit 1
fi

"$PY" "$(dirname "$0")/train.py"
