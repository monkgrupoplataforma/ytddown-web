import os
import re
import tempfile
import shutil

from flask import Flask, render_template, request, jsonify, send_file, after_this_request
import yt_dlp

app = Flask(__name__)

# Limite de segurança: rejeita URLs obviamente inválidas
URL_REGEX = re.compile(r"^https?://", re.IGNORECASE)


def _download(url, tipo):
    """Baixa para uma pasta temporária e devolve o caminho do arquivo gerado."""
    tmp_dir = tempfile.mkdtemp(prefix="ytdown_")

    outtmpl = os.path.join(tmp_dir, "%(title)s.%(ext)s")

    if tipo == "mp3":
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": outtmpl,
            "noplaylist": True,
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    else:  # mp4
        ydl_opts = {
            "format": "bv*+ba/best",
            "outtmpl": outtmpl,
            "merge_output_format": "mp4",
            "noplaylist": True,
        }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        # Após pós-processamento, o nome final pode mudar (ex.: .mp3)
        filename = ydl.prepare_filename(info)
        if tipo == "mp3":
            filename = os.path.splitext(filename)[0] + ".mp3"
        elif tipo == "mp4":
            base = os.path.splitext(filename)[0] + ".mp4"
            if os.path.exists(base):
                filename = base

    return tmp_dir, filename


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/download", methods=["POST"])
def download():
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()
    tipo = data.get("tipo") if data.get("tipo") in ("mp3", "mp4") else "mp4"

    if not url or not URL_REGEX.match(url):
        return jsonify({"error": "Cole um link válido (http/https)."}), 400

    try:
        tmp_dir, filepath = _download(url, tipo)
    except Exception as e:
        return jsonify({"error": f"Erro ao baixar: {e}"}), 500

    if not os.path.exists(filepath):
        shutil.rmtree(tmp_dir, ignore_errors=True)
        return jsonify({"error": "Arquivo não encontrado após o download."}), 500

    @after_this_request
    def cleanup(response):
        shutil.rmtree(tmp_dir, ignore_errors=True)
        return response

    return send_file(filepath, as_attachment=True,
                     download_name=os.path.basename(filepath))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
