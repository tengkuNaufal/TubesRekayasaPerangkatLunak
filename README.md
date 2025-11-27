# **Cashync POS — README**

![casync](https://github.com/user-attachments/assets/37e2b6de-1c5b-4f98-8cca-aa67bd4092b2)

Cashync adalah aplikasi **Point of Sale (POS)** berbasis **Python** yang menggunakan **SQLite** sebagai database lokal dan **PyQt5** sebagai antarmuka pengguna.
Aplikasi ini dirancang untuk kebutuhan kasir, manajemen produk, promo, member, serta pencatatan transaksi.

---

# **1. Install Prerequisites**

## **1.1 Install Git**

Digunakan untuk meng-clone repository.

### **Windows**

1. Download Git: [https://git-scm.com/downloads](https://git-scm.com/downloads)
2. Jalankan installer → klik *Next* sampai selesai.
3. Pastikan opsi **“Add Git Bash to PATH”** dicentang.
4. Verifikasi:

   ```
   git --version
   ```

### **Linux (Ubuntu/Debian)**

```
sudo apt update
sudo apt install git
git --version
```

### **MacOS**

```
brew install git
git --version
```

---

## **1.2 Install Python**

Download Python minimal **3.10**:
[https://www.python.org/downloads/](https://www.python.org/downloads/)

Pastikan opsi **“Add Python to PATH”** dicentang saat instalasi.

Cek versi:

```
python --version
```

---

## **1.3 Install Required Python Libraries**

Jalankan perintah:

```
pip install pyqt5 matplotlib openpyxl reportlab pandas
```

---

## **1.4 Multimedia Codec (Opsional)**

Jika sistem Anda tidak memiliki codec multimedia:
Install **K-Lite Codec Pack**:
[https://codecguide.com/download_kl.htm](https://codecguide.com/download_kl.htm)

---

# **2. Clone Repositories**

Pastikan Git sudah terinstall.

Clone repository:

```
git clone https://github.com/ashkar-scar/IF2150-2025-K01-G06-Casync.git
```

Masuk ke folder project:

```
cd IF2150-2025-K01-G06-Casync.git
```

---

# **3. Running Program**

Pastikan Anda sudah berada di direktori project.

Jalankan aplikasi:

```
python -m src.main
```

---

# **4. Database Structure (SQLite)**

Cashync menggunakan SQLite sebagai database lokal (`database.db`).
Berikut adalah struktur lengkap tabel yang digunakan dalam aplikasi.

---

# **A. Table: product**

Menyimpan informasi barang yang dijual.

| Field     | Type                     | Description                             |
| --------- | ------------------------ | --------------------------------------- |
| productID | INTEGER PK AUTOINCREMENT | ID unik produk                          |
| name      | TEXT                     | Nama produk                             |
| category  | TEXT                     | Kategori produk (Minuman, Makanan, dll) |
| price     | FLOAT                    | Harga satuan                            |
| stock     | INTEGER                  | Jumlah stok tersedia                    |
| imgPath   | TEXT                     | Lokasi file gambar produk               |

---

# **B. Table: members**

Menyimpan data pelanggan yang terdaftar sebagai member.

| Field        | Type                     | Description    |
| ------------ | ------------------------ | -------------- |
| id           | INTEGER PK AUTOINCREMENT | ID unik member |
| name         | TEXT                     | Nama lengkap   |
| phone_number | TEXT                     | Nomor telepon  |
| point        | INTEGER                  | Poin loyalitas |

---

# **C. Table: promo**

Menyimpan data konfigurasi promosi.

| Field           | Type                     | Description                |
| --------------- | ------------------------ | -------------------------- |
| promoID         | INTEGER PK AUTOINCREMENT | ID unik promo              |
| name            | TEXT                     | Nama promo                 |
| promoType       | TEXT                     | 'DISCOUNT' atau 'buyXGetY' |
| startDate       | TEXT                     | Tanggal mulai              |
| endDate         | TEXT                     | Tanggal berakhir           |
| isActive        | INTEGER                  | 1 = aktif, 0 = nonaktif    |
| discountType    | TEXT                     | 'PERCENT' atau 'NOMINAL'   |
| discountValue   | FLOAT                    | Nilai diskon               |
| targetProductID | INTEGER                  | Produk yang didiskon       |
| buyQty          | INTEGER                  | Syarat beli (Buy X Get Y)  |
| freeQty         | INTEGER                  | Jumlah bonus               |
| buyProductID    | INTEGER                  | Produk syarat beli         |
| freeProductID   | INTEGER                  | Produk gratis              |

---

# **D. Table: transactions**

Menyimpan riwayat transaksi penjualan.

| Field         | Type                     | Description               |
| ------------- | ------------------------ | ------------------------- |
| transactionID | INTEGER PK AUTOINCREMENT | ID transaksi              |
| cashierID     | INTEGER                  | ID kasir yang menangani   |
| memberID      | INTEGER                  | ID member (opsional)      |
| listProduct   | TEXT                     | JSON item yang dibeli     |
| promoID       | INTEGER                  | Promo yang digunakan      |
| paymentMethod | TEXT                     | Cash, Card, E-Wallet      |
| totalPayment  | FLOAT                    | Total akhir               |
| date          | TEXT                     | Tanggal & waktu transaksi |

---

# **E. Table: users**

Menyimpan data autentikasi karyawan.

| Field    | Type                     | Description              |
| -------- | ------------------------ | ------------------------ |
| id       | INTEGER PK AUTOINCREMENT | ID user                  |
| username | TEXT                     | Username login           |
| password | TEXT                     | Password yang di-hash    |
| role     | TEXT                     | 'manager' atau 'cashier' |

---

# **5. Folder Structure (Rekomendasi Penjelasan)**

Tambahan dokumentasi untuk memudahkan developer baru:

```
/src
  /models      → File yang berhubungan dengan database
  /views       → UI PyQt5
  /controllers → Logic aplikasi
  main.py      → Entry point aplikasi
/assets        → Gambar dan resource lain
/Database.db   → File SQLite
```

---

# **6. Fitur Utama**

* Manajemen produk
* Sistem member & poin
* Sistem promo (discount & buy X get Y)
* Manajemen user (role-based)
* Sistem transaksi + history
* Export laporan (Excel / PDF)
* UI modern berbasis PyQt5

