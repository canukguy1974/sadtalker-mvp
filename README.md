# SadTalker MVP (RunPod-ready)

Minimal API to turn **text + face image → talking video** using **SadTalker + Piper TTS**.

## Quick start (RunPod)

1. (Optional but recommended) Attach a `/data` network volume to your pod for checkpoints & cache.
2. Build:
   ```bash
   docker build -t sadtalker-mvp:cuda .
   ```
3. Run (with volume mounts):
   ```bash
   docker run --gpus all --rm -it \
     -p 3000:3000 \
     -v /data/checkpoints:/checkpoints \
     -v /data/cache:/root/.cache \
     -v $(pwd)/samples:/app/samples \
     sadtalker-mvp:cuda
   ```
   **No volume?** See alternatives below.
4. Test:
   ```bash
   curl http://localhost:3000/health
   curl -X POST http://localhost:3000/animate \
     -F "image=@samples/source.jpg" \
     -F "text=Hello from the MirrorMind MVP!" \
     --output result.mp4
   ```

## Environment variables

- `RETURN_JSON` (default `false`): return JSON file path instead of streaming MP4.
- `CKPT_DIR` (default `/checkpoints`)
- `RESULTS_DIR` (default `/app/results`)
- `PIPER_BIN` (default `piper`)
- `PIPER_MODEL` / `PIPER_CFG` (default `/checkpoints/piper/...`)

## Weights

Edit `download_weights.sh` with your **real SadTalker checkpoint URLs** (or place files into `/checkpoints`). Piper voice is auto-fetched.

## No network volume? Options

- **Bind-mount a workspace folder**:
  ```bash
  docker run --gpus all --rm -it \
    -p 3000:3000 \
    -v /workspace/checkpoints:/checkpoints \
    -v /workspace/cache:/root/.cache \
    sadtalker-mvp:cuda
  ```
  This avoids re-downloading during the *same* pod session.
- **Bake weights into the image** (larger build; slower first push/pull, but no runtime download).
- **Run fully ephemeral** (no mounts). It works, but every fresh container will re-download weights.

## Notes

- Remove `--enhancer gfpgan` in `app/sadtalker_runner.py` if you want faster runs.
- Torch build must match CUDA; the base image typically has a compatible runtime.

## Roadmap

- `/animate-url` endpoint (image by URL)
- `/animate-audio` (accept pre-made wav)
- Job queue to serialize GPU runs
