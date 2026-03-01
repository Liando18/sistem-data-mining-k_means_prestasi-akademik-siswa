<div align="center">

# 🎓 Sistem Data Mining Prestasi Akademik Siswa

**Analisis & Klasterisasi Prestasi Akademik Siswa dengan Algoritma K-Means**

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![MySQL](https://img.shields.io/badge/MySQL-005C84?style=for-the-badge&logo=mysql&logoColor=white)](https://mysql.com)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/html)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)](https://developer.mozilla.org/css)

*Aplikasi Web Data Mining · K-Means Clustering · Pendidikan*

</div>

---

## 📖 Deskripsi

**Sistem Data Mining Prestasi Akademik Siswa** adalah aplikasi web berbasis data mining yang dirancang untuk menganalisis dan mengklasterisasi prestasi akademik siswa menggunakan algoritma **K-Means Clustering**. Sistem ini membantu pihak sekolah dan guru dalam mengidentifikasi kelompok-kelompok siswa berdasarkan performa akademik mereka secara otomatis dan ilmiah.

Dengan pendekatan machine learning ini, sekolah dapat lebih mudah menentukan siswa mana yang memerlukan perhatian lebih, siswa yang berprestasi tinggi, maupun siswa dengan prestasi rata-rata — sehingga bimbingan dan intervensi dapat dilakukan secara lebih tepat sasaran.

### ✨ Fitur Utama

- 📊 **Klasterisasi K-Means** — Pengelompokan otomatis siswa berdasarkan nilai akademik
- 🏆 **Analisis Prestasi** — Identifikasi kelompok siswa berprestasi tinggi, sedang, dan rendah
- 📈 **Visualisasi Hasil** — Tampilan grafis hasil clustering yang mudah dipahami
- 🗄️ **Manajemen Data** — Input, simpan, dan kelola data nilai siswa via MySQL
- 🔐 **Autentikasi** — Sistem login untuk keamanan akses data
- ⚙️ **Konfigurasi Fleksibel** — Pengaturan jumlah klaster dan parameter dapat disesuaikan

---

## 🛠️ Tech Stack

| Kategori | Teknologi |
|---|---|
| **Backend** | Python, Flask |
| **Machine Learning** | K-Means Clustering (scikit-learn) |
| **Database** | MySQL |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Session Management** | Flask-Session |
| **ORM / DB Connector** | PyMySQL / Flask-MySQLdb |

---

## ⚙️ Prasyarat

Pastikan perangkat kamu sudah terinstal:

- **Python** >= 3.8
- **pip** (Python package manager)
- **MySQL** >= 8.x
- **Git**

---

## 📦 Cara Install

### 1. Clone Repository

```bash
git clone https://github.com/Liando18/sistem-data-mining-k_means_prestasi-akademik-siswa.git
cd sistem-data-mining-k_means_prestasi-akademik-siswa
```

### 2. Buat Virtual Environment (Direkomendasikan)

```bash
python -m venv venv

# Aktivasi di Windows
venv\Scripts\activate

# Aktivasi di macOS/Linux
source venv/bin/activate
```

### 3. Install Dependensi Python

```bash
pip install flask flask-session pymysql scikit-learn pandas numpy matplotlib
```

> Jika tersedia file `requirements.txt`, gunakan:
> ```bash
> pip install -r requirements.txt
> ```

### 4. Buat Database MySQL

Masuk ke MySQL dan buat database baru:

```sql
CREATE DATABASE datamining_prestasi;
```

### 5. Konfigurasi Aplikasi

Buka file `config.py` dan sesuaikan pengaturan berikut:

```python
# Konfigurasi Database
DB_HOST     = "localhost"
DB_USER     = "root"
DB_PASSWORD = ""
DB_NAME     = "datamining_prestasi"

# Konfigurasi Aplikasi
SECRET_KEY  = "your-secret-key-here"
```

### 6. Inisialisasi Database

Jalankan migrasi atau skrip SQL untuk membuat tabel (jika tersedia):

```bash
python app.py --init-db
# atau import file SQL secara manual via phpMyAdmin / MySQL CLI
```

---

## ▶️ Cara Menjalankan

### Jalankan Server Flask

```bash
python app.py
```

Aplikasi dapat diakses di: **[http://localhost:5000](http://localhost:5000)**

### Mode Debug (Development)

```bash
FLASK_ENV=development python app.py
```

---

## 📁 Struktur Folder

```
sistem-data-mining-k_means_prestasi-akademik-siswa/
│
├── app/                        # Modul aplikasi utama
│   ├── routes/                 # Definisi routing Flask
│   ├── models/                 # Model data & query database
│   └── utils/                  # Fungsi utilitas & K-Means logic
│
├── static/                     # Aset statis
│   ├── css/                    # File stylesheet
│   ├── js/                     # File JavaScript
│   └── img/                    # Gambar & ikon
│
├── flask_session/              # Penyimpanan sesi pengguna
│
├── app.py                      # Entry point aplikasi Flask
├── config.py                   # Konfigurasi database & aplikasi
└── .gitignore                  # File yang diabaikan Git
```

---

## 🔄 Alur Kerja Sistem

```
Input Data Nilai Siswa
        ↓
  Preprocessing Data
  (Normalisasi Nilai)
        ↓
  K-Means Clustering
  (Tentukan nilai K)
        ↓
  Pengelompokan Klaster
  ┌─────────────────┐
  │ Klaster Tinggi  │
  │ Klaster Sedang  │
  │ Klaster Rendah  │
  └─────────────────┘
        ↓
  Visualisasi & Laporan
```

---

## 📊 Contoh Klasterisasi

| Klaster | Kategori | Kriteria (Contoh) |
|---|---|---|
| **Klaster 1** | 🥇 Prestasi Tinggi | Rata-rata nilai ≥ 85 |
| **Klaster 2** | 🥈 Prestasi Sedang | Rata-rata nilai 70–84 |
| **Klaster 3** | 🥉 Perlu Bimbingan | Rata-rata nilai < 70 |

> *Jumlah klaster dan threshold dapat dikonfigurasi sesuai kebutuhan sekolah.*

---

## 🤝 Kontribusi

Kontribusi sangat disambut! Berikut caranya:

1. Fork repository ini
2. Buat branch fitur baru (`git checkout -b fitur/nama-fitur`)
3. Commit perubahan (`git commit -m 'Menambahkan fitur baru'`)
4. Push ke branch (`git push origin fitur/nama-fitur`)
5. Buat Pull Request

---

## 📄 Lisensi

Didistribusikan di bawah lisensi **MIT**. Lihat file `LICENSE` untuk informasi lebih lanjut.

---

<div align="center">

Dibuat dengan ❤️ menggunakan Python & Flask
untuk mendukung analisis data pendidikan yang lebih cerdas dan berbasis data

</div>
