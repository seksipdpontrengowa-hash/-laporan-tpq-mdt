from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
import sqlite3
import os
from werkzeug.utils import secure_filename
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
DB_PATH = os.path.join(BASE_DIR, 'reports.db')

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXT = {'png','jpg','jpeg','gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.',1)[1].lower() in ALLOWED_EXT

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_lembaga TEXT,
        nama_pembina TEXT,
        nama_operator TEXT,
        no_ijop TEXT,
        alamat TEXT,
        jumlah_laki INTEGER,
        jumlah_perempuan INTEGER,
        bulan TEXT,
        created_at TEXT
    )''')
    c.execute('''
    CREATE TABLE IF NOT EXISTS images (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        report_id INTEGER,
        filename TEXT,
        FOREIGN KEY(report_id) REFERENCES reports(id)
    )''')
    conn.commit()
    conn.close()

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.secret_key = 'change-this-secret-in-production'

init_db()

@app.route('/')
def index():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id,nama_lembaga,nama_operator,bulan,created_at FROM reports ORDER BY created_at DESC")
    rows = c.fetchall()
    conn.close()
    return render_template('index.html', reports=rows)

@app.route('/report/new', methods=['GET','POST'])
def new_report():
    if request.method == 'POST':
        # collect fields
        nama_lembaga = request.form.get('nama_lembaga','').strip()
        nama_pembina = request.form.get('nama_pembina','').strip()
        nama_operator = request.form.get('nama_operator','').strip()
        no_ijop = request.form.get('no_ijop','').strip()
        alamat = request.form.get('alamat','').strip()
        jumlah_laki = int(request.form.get('jumlah_laki') or 0)
        jumlah_perempuan = int(request.form.get('jumlah_perempuan') or 0)
        bulan = request.form.get('bulan','').strip()
        created_at = datetime.utcnow().isoformat()

        # validate minimal
        if not nama_lembaga or not nama_operator or not bulan:
            flash('Nama lembaga, nama operator dan bulan wajib diisi.')
            return redirect(request.url)

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('INSERT INTO reports (nama_lembaga,nama_pembina,nama_operator,no_ijop,alamat,jumlah_laki,jumlah_perempuan,bulan,created_at) VALUES (?,?,?,?,?,?,?,?,?)',
                  (nama_lembaga,nama_pembina,nama_operator,no_ijop,alamat,jumlah_laki,jumlah_perempuan,bulan,created_at))
        report_id = c.lastrowid

        # handle up to 5 images
        files = request.files.getlist('images')
        saved = 0
        for f in files:
            if f and allowed_file(f.filename) and saved < 5:
                filename = secure_filename(f.filename)
                # ensure unique filename
                fname = f"{report_id}_{saved}_{filename}"
                path = os.path.join(app.config['UPLOAD_FOLDER'], fname)
                f.save(path)
                c.execute('INSERT INTO images (report_id,filename) VALUES (?,?)', (report_id, fname))
                saved += 1

        conn.commit()
        conn.close()
        flash('Laporan berhasil disimpan.')
        return redirect(url_for('index'))
    return render_template('new_report.html')

@app.route('/report/<int:report_id>')
def view_report(report_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT * FROM reports WHERE id=?', (report_id,))
    report = c.fetchone()
    c.execute('SELECT filename FROM images WHERE report_id=?', (report_id,))
    images = c.fetchall()
    conn.close()
    return render_template('view_report.html', report=report, images=images)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
