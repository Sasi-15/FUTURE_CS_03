import os
import base64
import json
import subprocess  # <- lets us open folders
from flask import Flask, request, jsonify, send_file
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

app = Flask(__name__)

# Config
UPLOAD_DIR = os.environ.get("UPLOAD_DIR", "uploads")
KEY_B64 = os.environ.get("FILE_ENC_KEY_B64")
if not KEY_B64:
    raise ValueError("FILE_ENC_KEY_B64 environment variable not set")

KEY = base64.b64decode(KEY_B64)

os.makedirs(UPLOAD_DIR, exist_ok=True)
files_db = os.path.join(UPLOAD_DIR, "files.json")

# Load metadata
if os.path.exists(files_db):
    with open(files_db, "r") as f:
        metadata = json.load(f)
else:
    metadata = {}

def save_metadata():
    with open(files_db, "w") as f:
        json.dump(metadata, f, indent=2)

def encrypt_file(data):
    nonce = get_random_bytes(12)
    cipher = AES.new(KEY, AES.MODE_GCM, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(data)
    return nonce, tag, ciphertext

def decrypt_file(nonce, tag, ciphertext):
    cipher = AES.new(KEY, AES.MODE_GCM, nonce=nonce)
    return cipher.decrypt_and_verify(ciphertext, tag)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    raw = file.read()
    nonce, tag, ciphertext = encrypt_file(raw)
    fid = base64.urlsafe_b64encode(get_random_bytes(9)).decode().rstrip("=")
    path = os.path.join(UPLOAD_DIR, f"{fid}.bin")
    with open(path, "wb") as f:
        f.write(nonce + tag + ciphertext)
    metadata[fid] = {"filename": file.filename, "stored": path}
    save_metadata()
    return jsonify({"file_id": fid, "original_name": file.filename})

@app.route("/files", methods=["GET"])
def list_files():
    return jsonify(metadata)

@app.route("/download/<fid>", methods=["GET"])
def download(fid):
    if fid not in metadata:
        return jsonify({"error": "file not found"}), 404
    path = metadata[fid]["stored"]
    with open(path, "rb") as f:
        data = f.read()
    nonce, tag, ciphertext = data[:12], data[12:28], data[28:]
    plaintext = decrypt_file(nonce, tag, ciphertext)
    out_path = os.path.join(UPLOAD_DIR, f"dec_{metadata[fid]['filename']}")
    with open(out_path, "wb") as f:
        f.write(plaintext)
    return send_file(out_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
