#!/usr/bin/env bash
set -euo pipefail
: "${CKPT_DIR:=/checkpoints}"

mkdir -p "$CKPT_DIR"

echo ">> Place your SadTalker checkpoints here: $CKPT_DIR"
echo ">> Edit this script with your real URLs if you have mirrors."
# Example placeholders (replace with working links for your environment):
# wget -nc -O "$CKPT_DIR/mapping_00229-model.pth.tar" "https://.../mapping_00229-model.pth.tar"
# wget -nc -O "$CKPT_DIR/facevid2vid.pth"            "https://.../facevid2vid.pth"
# wget -nc -O "$CKPT_DIR/epoch_20.pth"               "https://.../audio2pose_00140-model.pth.tar"

# Piper voice model (English example)
mkdir -p "$CKPT_DIR/piper"
if [ ! -f "$CKPT_DIR/piper/en_US-amy-medium.onnx" ]; then
  wget -q -O "$CKPT_DIR/piper/en_US-amy-medium.onnx" \
    https://github.com/rhasspy/piper/releases/download/v0.0.3/en_US-amy-medium.onnx
  wget -q -O "$CKPT_DIR/piper/en_US-amy-medium.onnx.json" \
    https://github.com/rhasspy/piper/releases/download/v0.0.3/en_US-amy-medium.onnx.json
fi

echo "Weights checkpoint setup complete (Piper voice ready)."
