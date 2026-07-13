FROM python:3.12-slim

# ffmpeg é obrigatório para juntar vídeo+áudio (MP4) e converter MP3
RUN apt-get update && \
    apt-get install -y --no-install-recommends ffmpeg && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Render/Railway injetam a porta via variável PORT
ENV PORT=8000
EXPOSE 8000

# timeout alto porque downloads podem demorar
CMD gunicorn --bind 0.0.0.0:$PORT --workers 2 --timeout 600 app:app
