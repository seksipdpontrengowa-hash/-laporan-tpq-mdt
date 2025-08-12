# LAPORAN BULANAN KEGIATAN TPQ DAN MDT KABUPATEN GOWA TAHUN 2025-2026
A simple Flask web application for storing monthly education reports (TPQ & MDT).

Features:
- Create new report with fields:
  - Nama Lembaga
  - Nama Pembina
  - Nama Operator
  - No. IJOP
  - Alamat Lembaga
  - Jumlah Santri Laki-laki
  - Jumlah Santri Perempuan
  - Bulan (laporan bulan)
  - Upload up to 5 images (pembelajaran)
- View list of reports
- View report details and images
- SQLite database (reports.db)

## How to run (local)
1. Make sure Python 3.10+ is installed.
2. (Optional) Create and activate a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate   # linux / mac
   venv\Scripts\activate    # windows
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run the app:
   ```
   python app.py
   ```
5. Access in browser: http://localhost:5000

## Notes for deployment (to make accessible across networks/devices)
- Host on a server with public IP and open port 5000 (or use a reverse proxy like Nginx).
- For production, use a WSGI server (gunicorn/uvicorn) and set a secure secret key.
- Consider using cloud providers (DigitalOcean, AWS EC2), or Platform-as-a-Service (Render, Railway).
- If you want a mobile-app-like experience, you can wrap the web app with a WebView using platforms like Capacitor or Cordova.

## Database
The SQLite database `reports.db` is auto-created on first run.

## Folder structure
- app.py
- templates/ (HTML files)
- uploads/ (uploaded images)
- reports.db
- requirements.txt
- README.md

## Security / production recommendations
- Validate and sanitize inputs more strictly.
- Limit upload size, and scan uploads.
- Use TLS/HTTPS (Let's Encrypt).
- Use strong secret key and environment variables for configuration.
