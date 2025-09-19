# app/sadtalker_runner.py
import os, subprocess, uuid
from pathlib import Path

SAD_DIR = "/app/SadTalker"
CKPT_DIR = os.environ.get("CKPT_DIR", "/checkpoints")
RESULTS_DIR = os.environ.get("RESULTS_DIR", "/app/results")

Path(RESULTS_DIR).mkdir(parents=True, exist_ok=True)

def run_once(source_img: str, driven_wav: str) -> str:
    work_id = uuid.uuid4().hex
    out_dir = Path(RESULTS_DIR) / work_id
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        "python3", f"{SAD_DIR}/inference.py",
        "--driven_audio", driven_wav,
        "--source_image", source_img,
        "--checkpoint_dir", CKPT_DIR,
        "--result_dir", str(out_dir),
        "--preprocess", "full",
        "--enhancer", "gfpgan",
        "--still",
    ]

    env = os.environ.copy()
    env["PYTHONPATH"] = f"{SAD_DIR}:" + env.get("PYTHONPATH", "")

    proc = subprocess.run(cmd, env=env, cwd=SAD_DIR, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"SadTalker failed: {proc.stderr[:800]}")

    mp4_files = sorted(out_dir.glob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not mp4_files:
        raise RuntimeError("No MP4 produced by SadTalker")
    return str(mp4_files[0])
