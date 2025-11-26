# Cashync POS — README

![casync](https://github.com/user-attachments/assets/37e2b6de-1c5b-4f98-8cca-aa67bd4092b2)

Cashync adalah aplikasi Point of Sale (POS) berbasis Python yang menggunakan SQLite sebagai database lokal serta PyQt5 untuk antarmuka pengguna.


## 1. Install Prerequisites

### 1.1 Install Git
Git diperlukan untuk meng-clone repository.

#### Windows
1. Download Git dari: https://git-scm.com/downloads
2. Jalankan installer dan klik “Next” terus sampai selesai.
3. Pastikan opsi **“Add Git Bash to PATH”** dicentang.
4. Cek instalasi:
   git --version

#### Linux (Ubuntu/Debian)
sudo apt update
sudo apt install git
git --version

#### MacOS
brew install git
git --version

---

### 1.2 Install Python
Download Python versi minimal **3.10** dari link berikut:
https://www.python.org/downloads/

Saat instalasi, pastikan opsi **“Add Python to PATH”** dicentang.

Cek instalasi:
python --version

---

### 1.4 Install Required Python Libraries
Jalankan perintah berikut:
pip install pyqt5 matplotlib openpyxl reportlab pandas

### 1.5 Others
Jika sistem Anda tidak memiliki codec multimedia, maka kami merekomendasikan Anda
untuk install K-Lite Codec Pack dari link berikut :
https://codecguide.com/download_kl.htm


## 2. Clone Repositories

Pastikan Git sudah terinstall.

Clone repository:
git clone https://github.com/username/nama-repository.git

Masuk ke folder project:
cd nama-repository


## 3. Running Program

Setelah git clone repository aplikasi kami, pastikan anda di dalam path repository.

Lalu, untuk menjalankan program:
python -m src.main

