# app/main.py
import io, os
from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import JSONResponse, StreamingResponse
from app.tts import synth_text_to_wav
from app.sadtalker_runner import run_once

app = FastAPI(title="SadTalker MVP API", version="0.1.0")

RETURN_JSON = os.environ.get("RETURN_JSON", "false").lower() == "true"

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/animate")
async def animate(image: UploadFile, text: str = Form(...)):
    img_bytes = await image.read()
    img_path = f"/tmp/{image.filename}"
    with open(img_path, "wb") as f:
        f.write(img_bytes)

    wav_path = synth_text_to_wav(text)
    mp4_path = run_once(img_path, wav_path)

    if RETURN_JSON:
        return JSONResponse({"result": mp4_path})

    def iterfile():
        with open(mp4_path, "rb") as f:
            while True:
                chunk = f.read(1024 * 1024)
                if not chunk:
                    break
                yield chunk

    return StreamingResponse(iterfile(), media_type="video/mp4")
