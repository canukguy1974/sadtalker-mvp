#!/usr/bin/env bash
set -euo pipefail

# Folders (allow override)
: "${CKPT_DIR:=/checkpoints}"
: "${RESULTS_DIR:=/app/results}"

mkdir -p "$CKPT_DIR" /root/.cache "$RESULTS_DIR"

# One-time weights fetch (idempotent)
./download_weights.sh

# Make SadTalker importable
export PYTHONPATH="/app/SadTalker:${PYTHONPATH}"

# Start API
uvicorn app.main:app --host 0.0.0.0 --port 3000
