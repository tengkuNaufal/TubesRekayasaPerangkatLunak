import sqlite3
import os
import sys
from datetime import datetime, timedelta

# --- 1. SETUP PATH IMPORT ---
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

print("==========================================")
print("   FULL TESTING SUITE: PROMO MODEL")
print("==========================================\n")

try:
    from model.PromoModel import Promo, DiscountPromo, BuyXGetYPromo, load_promo_by_id
    from model.database import getConnection
    print("✅ Berhasil import PromoModel & database.py")
except ImportError as e:
    print(f"❌ Gagal Import: {e}")
    sys.exit(1)

# Setup Database Path
db_path = getConnection()

# BERSIHKAN DATA LAMA (Agar tidak error ID Duplicate saat di-run berkali-kali)
if os.path.exists(db_path):
    try:
        conn = sqlite3.connect(db_path)
        # Hapus ID test yang akan kita pakai (301, 302, 303)
        conn.execute("DELETE FROM promos WHERE promo_id IN (301, 302, 303)")
        conn.commit()
        conn.close()
    except: pass

# ==========================================
# TEST 1: DATABASE INITIALIZATION (InitDB)
# ==========================================
print("\n[TEST 1] Testing InitDB()...")
try:
    Promo.InitDB()
    # Verifikasi fisik tabel
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='promos'")
    if cur.fetchone():
        print("✅ Tabel 'promos' sukses dibuat.")
    else:
        print("❌ Tabel 'promos' GAGAL dibuat.")
    conn.close()
except Exception as e:
    print(f"❌ Error InitDB: {e}")

# ==========================================
# TEST 2: GETTER & SETTER (Encapsulation)
# ==========================================
print("\n[TEST 2] Testing Getter & Setter...")
# Buat objek dummy di memori
p_dummy = Promo(999, "Dummy", "TEST", "2023-01-01", "2023-12-31", True)

# Test Setter
p_dummy.setPromoID(303)
p_dummy.setName("Promo Uji Coba")
p_dummy.setType("DISCOUNT")
p_dummy.setDateRange("2024-01-01", "2024-12-31")
p_dummy.setActive(False)

# Test Getter (Verifikasi nilai)
check = (
    p_dummy.getPromoId() == 303 and
    p_dummy.getName() == "Promo Uji Coba" and
    p_dummy.getDateRange() == ("2024-01-01", "2024-12-31") and
    p_dummy.getActive() == False
)

if check:
    print("✅ Semua Getter & Setter berfungsi benar.")
else:
    print(f"❌ Getter/Setter Gagal. Data: {p_dummy.getName()}")

# ==========================================
# TEST 3: DISCOUNT PROMO (Full Lifecycle)
# ==========================================
print("\n[TEST 3] Testing DiscountPromo (ID 301)...")
today = datetime.now().strftime("%Y-%m-%d")
next_month = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")

# A. Konstruktor & Logika
p_disc = DiscountPromo(301, "Diskon Merdeka", today, next_month, True, "PERCENT", 20)

# Test calculateDiscount & applyDiscount
harga = 100000
bayar = p_disc.applyPromo(harga) # Harusnya 80.000
if bayar == 80000:
    print("✅ Logika Diskon (PERCENT) Benar.")
else:
    print(f"❌ Logika Diskon Salah. Hasil: {bayar}")

# B. Database Insert (add_promo)
try:
    p_disc.add_promo()
    print("✅ add_promo() Sukses.")
except Exception as e:
    print(f"❌ add_promo() Gagal: {e}")

# C. Update Data (updatePromo & save_state)
print("   ...Mengupdate Diskon jadi 50%...")
p_disc.updatePromo(name="Diskon SUPER", discountValue=50)

# Verifikasi Manual ke DB
conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("SELECT name, discount_value FROM promos WHERE promo_id=301")
row = cur.fetchone()
conn.close()

if row and row[0] == "Diskon SUPER" and row[1] == 50:
    print("✅ updatePromo() & save_state() Sukses.")
else:
    print("❌ Update Gagal.")

# ==========================================
# TEST 4: BUY X GET Y PROMO (Full Lifecycle)
# ==========================================
print("\n[TEST 4] Testing BuyXGetYPromo (ID 302)...")

# A. Konstruktor & Logika (Beli 2 Gratis 1)
p_bogo = BuyXGetYPromo(302, "Beli Kopi Gratis Gula", today, next_month, True, 2, 1, "Gula")

# Test checkEligibility & applyOffer
# Beli 5 item -> (5 // 2) * 1 = Gratis 2
bonus = p_bogo.applyPromo(5) 
if bonus == 2:
    print("✅ Logika BOGO Benar.")
else:
    print(f"❌ Logika BOGO Salah. Bonus: {bonus}")

# B. Database Insert
try:
    p_bogo.add_promo()
    print("✅ add_promo() Sukses.")
except Exception as e:
    print(f"❌ add_promo() Gagal: {e}")

# C. Update Data
p_bogo.updatePromo(name="Beli Kopi Gratis Susu", buyQty=3) # Ubah jadi Beli 3 Gratis 1

conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("SELECT name, buy_qty FROM promos WHERE promo_id=3")