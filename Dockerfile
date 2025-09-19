# Dockerfile
FROM nvidia/cuda:11.7.1-cudnn8-runtime-ubuntu22.04

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip python3-venv \
    git wget curl unzip \
    ffmpeg sox \
    && rm -rf /var/lib/apt/lists/*

# Piper CLI (optional offline TTS)
RUN mkdir -p /opt/piper && cd /opt/piper && \
    wget -q https://github.com/rhasspy/piper/releases/download/v0.0.3/piper_linux_x86_64.tar.gz && \
    tar xzf piper_linux_x86_64.tar.gz && rm piper_linux_x86_64.tar.gz
ENV PATH="/opt/piper:${PATH}"

WORKDIR /app
COPY requirements.txt ./
RUN pip3 install --no-cache-dir -r requirements.txt

COPY app ./app
COPY entrypoint.sh ./
RUN chmod +x entrypoint.sh

# SadTalker (submodule-less simple clone; feel free to vendor/pin)
RUN git clone https://github.com/OpenTalker/SadTalker.git && \
    cd SadTalker && git checkout 84b3bb9 || true

COPY download_weights.sh ./
RUN chmod +x download_weights.sh

EXPOSE 3000
ENTRYPOINT ["/app/entrypoint.sh"]
