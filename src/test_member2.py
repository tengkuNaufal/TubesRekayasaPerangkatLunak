import sqlite3
import os
import sys

# --- SETUP PATH (Agar tidak error import) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

print("==========================================")
print("   TESTING LENGKAP: LOGIKA & DATABASE")
print("==========================================\n")

try:
    from model.MemberModel import Member
    from model.database import getConnection
    print("✅ Import Berhasil.")
except ImportError as e:
    print(f"❌ Gagal Import: {e}")
    sys.exit(1)

# Hapus member ID 202 dulu (jika ada) biar test bersih
db_path = getConnection()
if os.path.exists(db_path):
    try:
        conn = sqlite3.connect(db_path)
        conn.execute("DELETE FROM members WHERE id = 202")
        conn.commit()
        conn.close()
    except: pass

# Pastikan tabel ada
Member.InitDB()

# ==========================================
# 1. TEST KONSTRUKTOR & SELEKTOR
# ==========================================
print("\n[1] Testing Konstruktor & Selektor...")
# Skenario: Bikin member baru di Memori (Belum masuk DB)
# ID: 202, Nama: Siti Aminah, Poin: 100, HP: 08111
m2 = Member(202, "Siti Aminah", 100, "08111")

# Cek apakah Selektor (Getter) mengembalikan nilai yang sesuai
print(f"    ID       : {m2.getID()}")
print(f"    Nama     : {m2.getName()}")
print(f"    Poin     : {m2.getPoint()}")
print(f"    No HP    : {m2.getPhoneNumber()}")

if m2.getName() == "Siti Aminah" and m2.getPoint() == 100:
    print("✅ Konstruktor & Selektor BENAR.")
else:
    print("❌ Konstruktor/Selektor SALAH.")

# ==========================================
# 2. TEST addPoint()
# ==========================================
print("\n[2] Testing addPoint()...")
print(f"    Poin Awal: {m2.getPoint()}")
m2.addPoint(50) # Tambah 50
print(f"    Poin Baru: {m2.getPoint()}")

if m2.getPoint() == 150: # 100 + 50
    print("✅ addPoint BENAR (100 + 50 = 150).")
else:
    print("❌ addPoint SALAH.")

# ==========================================
# 3. TEST redeemPoints()
# ==========================================
print("\n[3] Testing redeemPoints()...")

# Kasus A: Redeem Berhasil (Poin cukup)
hasil_a = m2.redeemPoints(20) # Tukar 20 poin
print(f"    Redeem 20: {'Berhasil' if hasil_a else 'Gagal'} -> Sisa Poin: {m2.getPoint()}")

# Kasus B: Redeem Gagal (Poin tidak cukup)
hasil_b = m2.redeemPoints(1000) # Tukar 1000 poin (padahal cuma punya 130)
print(f"    Redeem 1000: {'Berhasil' if hasil_b else 'Gagal'} -> Sisa Poin: {m2.getPoint()}")

if hasil_a == True and hasil_b == False and m2.getPoint() == 130:
    print("✅ redeemPoints LOGIKA BENAR.")
else:
    print("❌ redeemPoints LOGIKA SALAH.")

# ==========================================
# 4. TEST updateMemberInfo()
# ==========================================
print("\n[4] Testing updateMemberInfo()...")
print(f"    Info Lama: {m2.getName()} | {m2.getPhoneNumber()}")

# Ubah nama jadi "Siti A. S.Kom" dan HP jadi "08999"
m2.updateMemberInfo(name="Siti A. S.Kom", phoneNumber="08999")

print(f"    Info Baru: {m2.getName()} | {m2.getPhoneNumber()}")

if m2.getName() == "Siti A. S.Kom" and m2.getPhoneNumber() == "08999":
    print("✅ updateMemberInfo BENAR.")
else:
    print("❌ updateMemberInfo SALAH.")

# ==========================================
# 5. TEST getMemberInfo() (Return Dictionary)
# ==========================================
print("\n[5] Testing getMemberInfo()...")
info_dict = m2.getMemberInfo()
print(f"    Output Dictionary: {info_dict}")

if info_dict["Nama"] == "Siti A. S.Kom" and info_dict["Point"] == 130:
    print("✅ getMemberInfo BENAR.")
else:
    print("❌ getMemberInfo SALAH.")

# ==========================================
# 6. FINALISASI KE DATABASE
# ==========================================
print("\n[6] Menyimpan ke Database (Insert & Save State)...")
# Ingat! Semua perubahan di atas (1-5) masih di MEMORI (RAM).
# Kita harus panggil add_member() (karena dia member baru) 
# Tapi karena datanya sudah kita ubah-ubah, add_member akan memasukkan data TERAKHIR.

try:
    if m2.add_member():
        print("✅ add_member SUKSES: Data Siti A. S.Kom masuk ke DB.")
        
        # Mari kita verifikasi langsung ke file DB
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM members WHERE id = 202")
        data = cursor.fetchone()
        conn.close()
        
        print(f"    Data di SQLite: {data}")
        # Data harus: (202, 'Siti A. S.Kom', '08999', 130) 
        # (Urutan kolom tergantung create table Anda)
        
        if data and "Siti A. S.Kom" in data and 130 in data:
            print("\n🏆 KESIMPULAN AKHIR: SEMUA FITUR BERJALAN SEMPURNA!")
        else:
            print("\n⚠️ Data masuk tapi isinya tidak sesuai harapan.")
            
    else:
        print("❌ Gagal Insert ke DB.")
except Exception as e:
    print(f"❌ Error Database: {e}")