# 🔐 Secure File Sharing System (Task 3 – Future Interns)

This project is part of my **Cybersecurity Internship at Future Interns (Task 3)**.  
It demonstrates a **secure file upload & download system** where files are:

- ✅ Encrypted at rest using **AES-256-GCM**  
- ✅ Decrypted only at download  
- ✅ Tracked via metadata in JSON  
- ✅ Tested using **Postman**

---

## 🚀 Features
- File Upload → Automatically encrypted before saving (stored as `.bin`)  
- File Download → Decrypted on the fly, original file recovered  
- AES-GCM → Provides **confidentiality + integrity**  
- Metadata JSON → Keeps track of filenames and file IDs  

---

## 🛠️ Tech Stack
- **Flask** (Python web framework)  
- **PyCryptodome** (AES encryption)  
- **Postman** (API testing)  
- **Git & GitHub** (version control & hosting)  

---

## 📸 Screenshots
Some key steps from setup and testing:

1. Python environment setup  
2. Dependency installation  
3. AES key generation  
4. Setting environment variables  
5. Flask server running  
6. Uploading a test file (Postman)  
7. Listing stored files  
8. Downloading & verifying file  

*(see `/screenshots` folder for full images)*

---

 ## Final GitHub Repo Structure
FUTURE_CS_03/
│── app.py
│── requirements.txt
│── README.md
│── SECURITY_OVERVIEW.txt
│── .env.example
│── .gitignore
│── uploads/          # (empty in repo — add to .gitignore)
│── screenshots/      # with your 8 PNGs

--- 

## ⚡ Quickstart (Run Locally)

# Clone repo
git clone https://github.com/<your-username>/FUTURE_CS_03.git
cd FUTURE_CS_03

# Setup virtual environment
python -m venv venv
source venv/bin/activate   # Windows: .\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Generate key
python -c "import os,base64; print(base64.b64encode(os.urandom(32)).decode())"

# Export variables
export FILE_ENC_KEY_B64=<paste-key>
export UPLOAD_DIR=uploads

# Run app
python app.py

---

## Notes:
🛡️ Security Overview

AES-256 GCM ensures both confidentiality & integrity.
Key is loaded from environment variable (never hardcoded).
Uploads directory is ignored in Git to avoid leaking sensitive files.

Recommendations for production:

Use HTTPS
Store keys in KMS or Vault
Add authentication & malware scanning
Implement rate-limiting

