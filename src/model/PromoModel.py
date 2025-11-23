import sqlite3
from model.database import getConnection
from datetime import datetime

class Promo:
    def InitDB():
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS promos (
                promo_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                type TEXT NOT NULL,
                start_date TEXT NOT NULL,
                end_date TEXT NOT NULL,
                is_active INTEGER DEFAULT 1,
                discount_type TEXT,
                discount_value REAL,
                buy_qty INTEGER,
                free_qty INTEGER,
                free_product TEXT
            )
        ''')
        conn.commit()
        conn.close()
        print("Database Promo berhasil diinisialisasi.")
    @staticmethod
    def Connect():
        return sqlite3.connect(getConnection())

    def __init__(self, promoID, name, type, startDate, endDate, isActive):
        self._promoID = promoID
        self._name = name
        self._type = type
        self._dateRange = (startDate, endDate)
        self._isActive = isActive

    def setPromoID(self, ID):
        self._promoID = ID
    def setName(self, name):
        self._name = name
    def setType(self, type):
        self._type = type
    def setDateRange(self, startDate, endDate):
        self._dateRange = (startDate, endDate)
    def setActive(self, active):
        self._isActive = active

    def getPromoId(self):
        return self._promoID
    def getName(self):
        return self._name
    def getType(self):
        return self._type
    def getDateRange(self):
        return self._dateRange
    def getActive(self):
        return self._isActive
    
    def isValid(self):
        start_date, end_date = self._dateRange
        
        today = datetime.now().strftime("%Y-%m-%d")

        if start_date <= today <= end_date:
            return True
        else:
            print(f"[INFO] Promo '{self._name}' belum mulai atau sudah kadaluarsa.")
            return False
    def add_promo(self):
        """Menyimpan data baru ke DB (INSERT)."""
        conn = self.Connect()
        cursor = conn.cursor()
        try:
            # Kita siapkan nilai default None untuk atribut anak
            disc_type = getattr(self, 'discount_type', None)
            disc_val  = getattr(self, 'discount_value', None)
            buy_q     = getattr(self, 'buy_qty', None)
            free_q    = getattr(self, 'free_qty', None)
            free_prod = getattr(self, 'free_product', None)

            start, end = self._dateRange

            cursor.execute('''
                INSERT INTO promos (
                    promo_id, name, type, start_date, end_date, is_active,
                    discount_type, discount_value,
                    buy_qty, free_qty, free_product
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                self._promoID, self._name, self._type, start, end, 1 if self._isActive else 0,
                disc_type, disc_val,
                buy_q, free_q, free_prod
            ))
            conn.commit()
            print(f"[DB] Promo '{self._name}' berhasil ditambahkan.")
        except sqlite3.IntegrityError:
            print(f"[ERROR] ID Promo {self._promoID} sudah ada.")
        finally:
            conn.close()

    def save_state(self):
        """Mengupdate data yang ada di DB (UPDATE)."""
        conn = self.Connect()
        cursor = conn.cursor()
        try:
            # Ambil atribut anak (jika ada, jika tidak None)
            disc_type = getattr(self, 'discount_type', None)
            disc_val  = getattr(self, 'discount_value', None)
            buy_q     = getattr(self, 'buy_qty', None)
            free_q    = getattr(self, 'free_qty', None)
            free_prod = getattr(self, 'free_product', None)
            
            start, end = self._dateRange

            cursor.execute('''
                UPDATE promos SET
                    name=?, type=?, start_date=?, end_date=?, is_active=?,
                    discount_type=?, discount_value=?,
                    buy_qty=?, free_qty=?, free_product=?
                WHERE promo_id=?
            ''', (
                self._name, self._type, start, end, 1 if self._isActive else 0,
                disc_type, disc_val,
                buy_q, free_q, free_prod,
                self._promoID
            ))
            conn.commit()
            print(f"[DB] State Promo '{self._name}' berhasil diupdate.")
        except Exception as e:
            print(f"[ERROR] Gagal update: {e}")
        finally:
            conn.close()

    # method abstract
    def applyPromo(self): pass 
    def updatePromo(self): pass
# --- 2. SUBCLASS: DISCOUNT PROMO ---
class DiscountPromo(Promo):
    def __init__(self, promoID, name, startDate, endDate, isActive, discountType, discountValue):
        super().__init__(promoID, name, "DISCOUNT", startDate, endDate, isActive)
        self.discount_type = discountType   # PERCENT / FIXED
        self.discount_value = discountValue

    def calculateDiscount(self, price):
        if self.discount_type == "PERCENT":
            return price * (self.discount_value / 100)
        elif self.discount_type == "FIXED":
            return self.discount_value
        return 0

    def applyDiscount(self, price):
        # Fungsi pembungkus logika diskon
        potongan = self.calculateDiscount(price)
        return max(0, price - potongan)

    # Override
    def applyPromo(self, price):
        if self.isValid():
            final_price = self.applyDiscount(price)
            print(f"--> [DISKON] Awal: {price}, Diskon: {self.discount_value} ({self.discount_type}), Akhir: {final_price}")
            return final_price
        return price
    
    def updatePromo(self, name=None, discountValue=None):
        if name: self.setName(name)
        if discountValue: self.discount_value = discountValue
        self.save_state() # Simpan perubahan ke DB


# --- 3. SUBCLASS: BUY X GET Y PROMO ---
class BuyXGetYPromo(Promo):
    def __init__(self, promoID, name, startDate, endDate, isActive, buyQty, freeQty, freeProduct):
        super().__init__(promoID, name, "BUY_X_GET_Y", startDate, endDate, isActive)
        self.buy_qty = buyQty
        self.free_qty = freeQty
        self.free_product = freeProduct

    def checkEligibility(self, cartQty):
        return cartQty >= self.buy_qty

    def applyOffer(self, cartQty):
        return (cartQty // self.buy_qty) * self.free_qty

    # Override
    def applyPromo(self, cartQty):
        if self.isValid():
            if self.checkEligibility(cartQty):
                bonus = self.applyOffer(cartQty)
                print(f"--> [BONUS] Beli {cartQty}, Gratis {bonus} pcs {self.free_product}")
                return bonus
            else:
                print(f"--> [INFO] Belum memenuhi syarat. Min Beli: {self.buy_qty}")
        return 0

    def updatePromo(self, name=None, buyQty=None):
        if name: self.setName(name)
        if buyQty: self.buy_qty = buyQty
        self.save_state() # Simpan perubahan ke DB


# --- FUNGSI HELPER UNTUK LOAD DATA DARI DB ---
def load_promo_by_id(id_promo):
    """Factory Function: Mengambil data DB dan mengubahnya kembali jadi Objek Python"""
    conn = sqlite3.connect(getConnection())
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM promos WHERE promo_id = ?", (id_promo,))
    row = cursor.fetchone()
    conn.close()

    if row:
        # Mapping kolom DB sesuai urutan CREATE TABLE
        # 0:id, 1:name, 2:type, 3:start, 4:end, 5:active, 
        # 6:disc_type, 7:disc_val, 8:buy_qty, 9:free_qty, 10:free_prod
        p_id, name, p_type, start, end, active = row[0], row[1], row[2], row[3], row[4], bool(row[5])

        if p_type == "DISCOUNT":
            return DiscountPromo(p_id, name, start, end, active, row[6], row[7])
        elif p_type == "BUY_X_GET_Y":
            return BuyXGetYPromo(p_id, name, start, end, active, row[8], row[9], row[10])
        
    print("Promo tidak ditemukan.")
    return None
