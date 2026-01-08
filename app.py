import os
import tempfile
import shutil
from flask import Flask, render_template, request, send_file, jsonify
from werkzeug.utils import secure_filename
from pypdf import PdfReader, PdfWriter

app = Flask(__name__)


def validate_pdf(path):
    try:
        PdfReader(path, strict=False)
        return True
    except Exception:
        return False


def cleanup_all(temp_dir, merged_path):
    try:
        if os.path.exists(merged_path):
            os.remove(merged_path)
    except Exception:
        pass
    try:
        if os.path.isdir(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)
    except Exception:
        pass


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/merge")
def merge():
    if "files" not in request.files:
        return jsonify({"error": "No files uploaded"}), 400
    files = request.files.getlist("files")
    if not files:
        return jsonify({"error": "No files uploaded"}), 400

    temp_dir = tempfile.mkdtemp(prefix="pdf_upload_")
    saved_paths = []

    for i, f in enumerate(files):
        if not f or f.filename == "":
            continue
        filename = secure_filename(f.filename)
        if not filename.lower().endswith(".pdf"):
            cleanup_all(temp_dir, "")
            return jsonify({"error": f"{filename} is not a PDF"}), 400
        path = os.path.join(temp_dir, f"{i:06d}_{filename}")
        f.save(path)
        if not validate_pdf(path):
            cleanup_all(temp_dir, "")
            return jsonify({"error": f"{filename} is invalid or corrupted"}), 400
        saved_paths.append(path)

    if not saved_paths:
        cleanup_all(temp_dir, "")
        return jsonify({"error": "No valid PDF files"}), 400

    writer = PdfWriter()
    try:
        for p in saved_paths:
            reader = PdfReader(p, strict=False)
            for page in reader.pages:
                writer.add_page(page)
    except Exception:
        cleanup_all(temp_dir, "")
        return jsonify({"error": "Failed to merge PDFs"}), 500

    fd, merged_path = tempfile.mkstemp(prefix="merged_", suffix=".pdf")
    with os.fdopen(fd, "wb") as out:
        writer.write(out)

    response = send_file(merged_path, as_attachment=True, download_name="merged.pdf")
    response.call_on_close(lambda: cleanup_all(temp_dir, merged_path))
    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False, threaded=True)
