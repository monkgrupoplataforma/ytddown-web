# 🥥 ytdown-web

Versão web do seu downloader de vídeos (yt-dlp), pronta para deploy no **Render**.
Suporta **MP4** (vídeo+áudio com merge) e **MP3** (conversão de áudio) graças ao ffmpeg incluído no Docker.

## Rodar localmente

Precisa do [ffmpeg](https://ffmpeg.org/) instalado (`brew install ffmpeg` no Mac).

```bash
cd ytdown-web
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abra http://localhost:5000

### Ou com Docker (idêntico ao servidor)

```bash
docker build -t ytdown .
docker run -p 8000:8000 ytdown
```

## Deploy no Render (grátis)

1. Suba esta pasta para um repositório no GitHub.
2. Em https://render.com → **New +** → **Web Service** → conecte o repositório.
3. O Render detecta o `render.yaml` e o `Dockerfile` automaticamente (runtime **Docker**).
4. Deixe o plano **Free** e clique em **Create Web Service**.
5. Em poucos minutos você recebe uma URL pública (ex.: `https://ytdown-web.onrender.com`).

> No plano grátis o serviço "hiberna" após inatividade — a primeira requisição depois de um tempo demora ~30s para acordar. Downloads grandes também podem demorar.

## Aviso

Baixar conteúdo do YouTube/etc. pode violar os Termos de Serviço dessas plataformas.
Use por sua conta e risco, apenas para conteúdo que você tem direito de baixar.
