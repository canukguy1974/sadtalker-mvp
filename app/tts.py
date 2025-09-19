# app/tts.py
import os, subprocess, tempfile, uuid
from pathlib import Path

PIPER_BIN = os.environ.get("PIPER_BIN", "piper")
PIPER_MODEL = os.environ.get("PIPER_MODEL", "/checkpoints/piper/en_US-amy-medium.onnx")
PIPER_CFG = os.environ.get("PIPER_CFG", "/checkpoints/piper/en_US-amy-medium.onnx.json")
REMOTE_TTS_URL = os.environ.get("REMOTE_TTS_URL", "")  # not implemented in MVP

def synth_text_to_wav(text: str) -> str:
    if REMOTE_TTS_URL:
        raise NotImplementedError("REMOTE_TTS_URL set, but remote client not implemented in MVP")

    if not Path(PIPER_MODEL).exists():
        raise RuntimeError("Piper voice model not found. Check /checkpoints/piper.")

    out_wav = Path(tempfile.gettempdir()) / f"tts-{uuid.uuid4().hex}.wav"
    cmd = [PIPER_BIN, "--model", PIPER_MODEL, "--config", PIPER_CFG, "-f", str(out_wav)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    _ = proc.communicate(text.encode("utf-8"))
    if proc.returncode != 0 or not out_wav.exists():
        raise RuntimeError("Piper synthesis failed")
    return str(out_wav)
