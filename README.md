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
* Sistem member & poin (termasuk **penukaran poin** saat transaksi)
* Sistem promo (discount & buy X get Y)
* Manajemen user (role-based)
* Sistem transaksi + history
* Export laporan (Excel / PDF)
* UI modern berbasis PyQt5

---

# **7. Sistem Poin Member**

Cashync memiliki fitur loyalitas member dengan sistem poin:

## **7.1 Mendapatkan Poin**
- Member mendapat **5% poin** dari total pembayaran setiap transaksi
- Contoh: Total pembayaran Rp 100.000 → dapat +5 poin

## **7.2 Menggunakan Poin**
- Poin dapat ditukar untuk potongan harga saat transaksi
- **Rate konversi:** 10 poin = Rp 1.000 (1 poin = Rp 100)
- Maksimal poin yang digunakan tidak boleh melebihi total pembayaran

## **7.3 Cara Penggunaan:**
1. Pilih/cari member saat transaksi
2. Masukkan jumlah poin yang ingin digunakan atau klik **"Max"** untuk menggunakan poin maksimal
3. Klik **"Pakai"** untuk menerapkan potongan
4. Potongan poin akan ditampilkan di bagian subtotal

---

# **8. Sistem Promo**

## **8.1 Promo Diskon (DISCOUNT)**
Memberikan potongan harga pada produk tertentu:
- **PERCENT:** Potongan persentase (misal: 20%)
- **FIXED:** Potongan nominal tetap (misal: Rp 5.000)

## **8.2 Promo Buy X Get Y**
Memberikan produk gratis setelah pembelian sejumlah tertentu:

### Logika Perhitungan:
Untuk promo **Buy 2 Get 1** (beli 2 gratis 1):

| Qty Beli | Qty Bayar | Qty Gratis |
|----------|-----------|------------|
| 1        | 1         | 0          |
| 2        | 2         | 0          |
| 3        | 2         | 1          |
| 4        | 3         | 1          |
| 5        | 4         | 1          |
| 6        | 4         | 2          |

### Rumus:
```
groupSize = buyQty + freeQty
completeGroups = totalQty // groupSize
remainder = totalQty % groupSize
freeItems = (completeGroups * freeQty) + max(0, remainder - buyQty)
paidItems = totalQty - freeItems
```

### Catatan:
- Promo yang **pertama kali muncul** di overview akan diprioritaskan
- Hanya **satu promo** yang aktif per transaksi
- Promo harus dalam periode aktif dan status **isActive = 1**

---

# **9. Daftar Modul**

Bagian ini berisi daftar lengkap modul yang telah diimplementasikan dalam aplikasi.
Setiap folder merepresentasikan bagian dari arsitektur MVC:
- controller → logic / penghubung antara model & view
- model → struktur data dan akses database
- view → antarmuka PyQt5 yang berinteraksi dengan pengguna

## 9.1. Folder: /src/controller/
1. EmployeeController.py
2. InventoryController.py
3. LoginController.py
4. MemberController.py
5. ProductController.py
6. PromoController.py
7. ReceiptController.py
8. ReportController.py
9. TransactionController.py

## 9.2. Folder: /src/model/
1. Database.py
2. MemberModel.py
3. ProductModel.py
4. PromoModel.py
5. ReceiptModel.py
6. ReportModel.py
7. TransactionModel.py
8. UserModel.py

## 9.3. Folder: /src/view/
1. FormEmployee.py
2. FormLogin.py
3. InventoryView.py
4. ManagerDashboard.py
5. MemberView.py
6. ProductView.py
7. PromoView.py
8. ReportView.py
9. TransactionView.py

---

# **10. Mapping/Pembagian Modul**

Bagian ini menjelaskan hubungan antara setiap Use Case dan modul yang digunakan.

| Use Case                | Modul Controller                               | Modul Model                                                             | Modul View        |
|-------------------------|------------------------------------------------|-------------------------------------------------------------------------|-------------------|
| UC01 – Login            | LoginController                                | UserModel                                                               | FormLogin         |
| UC02 – Transaksi        | TransactionController, ReceiptController       | ProductModel, MemberModel, PromoModel, TransactionModel, ReceiptModel   | TransactionView   |
| UC03 – Member           | MemberController                               | MemberModel                                                             | MemberView        |
| UC04 – Promosi          | PromoController                                | PromoModel                                                              | PromoView         |
| UC05 – Stok             | InventoryController                            | ProductModel                                                            | InventoryView     |
| UC06 – Pegawai          | EmployeeController                             | UserModel (pegawai)                                                     | FormEmployee      |
| UC07 – Produk           | ProductController                              | ProductModel                                                            | ProductView       |
| UC08 – Dashboard        | ReportController                               | ReportModel                                                             | ManagerDashboard  |

---

# **11. Changelog / Update Terbaru**

## **v1.1.0 - 29 Desember 2025**

### ✅ Perbaikan Bug:
- **Fix Buy X Get Y Promo:** Perbaikan logika perhitungan promo. Sebelumnya Buy 2 Get 1 memberikan gratis pada item ke-2, sekarang sudah benar memberikan gratis pada item ke-3.
- **Fix Prioritas Promo:** Promo yang pertama muncul di overview sekarang diprioritaskan.
- **Fix validasi promo:** Hanya promo yang valid (aktif dan dalam periode) yang akan diterapkan.

### ✨ Fitur Baru:
- **Sistem Penggunaan Poin Member:**
  - Member dapat menukar poin untuk potongan harga
  - Rate konversi: 10 poin = Rp 1.000
  - Tombol "Max" untuk menggunakan poin maksimal
  - Preview potongan secara real-time
  - Informasi poin ditampilkan di struk transaksi

### 🔧 Perubahan Teknis:
- Refactor `BuyXGetYPromo.applyPromo()` menggunakan logika group-based
- Update `TransactionController.changeQty()` untuk perhitungan promo yang lebih akurat
- Update `ReceiptController` untuk menampilkan potongan poin di struk
- Penambahan UI komponen untuk input poin di `TransactionView`
