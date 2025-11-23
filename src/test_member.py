import sqlite3
import os
import sys

# --- 1. SETUP PATH IMPORT ---
# Agar bisa import dari folder 'model' di sebelahnya
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

print("==========================================")
print("   MULAI TESTING (MODE RELATIVE PATH)")
print("==========================================\n")

try:
    # Import Class dan Fungsi Koneksi
    from model.MemberModel import Member
    from model.database import getConnection
    print("✅ Berhasil import MemberModel & database.py")
except ImportError as e:
    print(f"❌ Gagal Import: {e}")
    print("   Pastikan file ada di folder 'model' dan namanya benar.")
    sys.exit(1)

# Ambil nama database dari kode Anda ("Database.db")
db_name = getConnection()
print(f"📂 Target Database: {db_name}")
print(f"📍 Lokasi File: {os.path.abspath(db_name)}") 
# ^^^ Ini akan memberi tahu Anda di mana file itu sebenarnya dibuat

# --- 2. BERSIHKAN DB LAMA (RESET) ---
if os.path.exists(db_name):
    try:
        os.remove(db_name)
        print("🧹 Database lama dihapus (Mulai dari 0).")
    except PermissionError:
        print("⚠️  Gagal menghapus DB lama (sedang dipakai), lanjut testing...")

# --- TEST 1: InitDB ---
print("\n[TEST 1] InitDB...")
try:
    Member.InitDB()
    print("✅ InitDB Sukses.")
except Exception as e:
    print(f"❌ InitDB Gagal: {e}")

# --- TEST 2: Insert Member ---
print("\n[TEST 2] Add Member...")
m1 = Member(101, "Budi Santoso", 0, "08123456789")

try:
    if m1.add_member():
        print("✅ Member ditambahkan.")
    else:
        print("⚠️  Gagal (Mungkin ID duplikat).")
except AttributeError as e:
    print(f"❌ ERROR TYPO: {e}")
    print("   (Pastikan di MemberModel.py pakai self._name, bukan self.name)")
    # Insert manual biar test lanjut
    conn = sqlite3.connect(db_name)
    conn.execute("INSERT OR IGNORE INTO members VALUES (101, 'Budi Santoso', 0, '08123456789')")
    conn.commit()
    conn.close()

# --- TEST 3: Save State ---
print("\n[TEST 3] Update & Save State...")
m1.addPoint(500)
m1.updateMemberInfo(name="Budi Ganteng")

try:
    m1.save_state()
    print("✅ save_state dieksekusi.")
except Exception as e:
    print(f"❌ Error save_state: {e}")

# --- TEST 4: Verifikasi Data ---
print("\n[TEST 4] Verifikasi Data di SQLite...")

if os.path.exists(db_name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Cek apakah data tersimpan
    cursor.execute("SELECT * FROM members WHERE id = 101")
    data = cursor.fetchone()
    conn.close()

    print(f"📄 Data ditemukan: {data}")

    # Validasi Isi Data
    if data:
        # Cek poin 500 dan nama Budi Ganteng
        # Kita pakai logika 'in' biar aman kalau urutan kolom beda
        if 500 in data and "Budi Ganteng" in data:
            print("\n🏆 KESIMPULAN: SUKSES! Data tersimpan dengan benar.")
        else:
            print("\n⚠️  Data ditemukan tapi isinya SALAH (Belum terupdate).")
    else:
        print("\n❌ Data ID 101 Kosong.")
else:
    print(f"\n❌ File '{db_name}' tidak ditemukan di folder ini.")