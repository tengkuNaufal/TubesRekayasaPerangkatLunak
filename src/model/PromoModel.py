import sqlite3
from src.model.database import getConnection
from datetime import datetime


# ============================================================
# ENTITY BASE CLASS: Promo
# ============================================================
class Promo:
    def __init__(
        self,
        promoID=None,
        name=None,
        promoType=None,
        startDate=None,
        endDate=None,
        isActive=1,
        targetProductID=None,     # untuk diskon produk tertentu
        buyProductID=None,        # untuk buy x get y
        discountType=None,
        discountValue=None,
        buyQty=None,
        freeQty=None,
        freeProductID=None
    ):
        self.promoID = promoID
        self.name = name
        self.promoType = promoType
        self.startDate = startDate
        self.endDate = endDate
        self.isActive = isActive
        
        # Optional for discount
        self.discountType = discountType      # PERCENT / FIXED
        self.discountValue = discountValue    # number
        self.targetProductID = targetProductID

        # Optional for buy x get y
        self.buyQty = buyQty
        self.freeQty = freeQty
        self.buyProductID = buyProductID
        self.freeProductID = freeProductID

    # Check if promo is valid today
    def isValid(self):
        today = datetime.now().strftime("%Y-%m-%d")
        return (
            self.isActive == 1
            and self.startDate <= today <= self.endDate
        )

    # To be overridden by subclasses
    def applyPromo(self, *args, **kwargs):
        raise NotImplementedError("applyPromo harus diimplementasikan di subclass")


# ============================================================
# SUBCLASS: DiscountPromo
# ============================================================
class DiscountPromo(Promo):
    def __init__(
        self, promoID=None, name=None, startDate=None,
        endDate=None, isActive=1, discountType=None, discountValue=None,
        targetProductID=None
    ):
        super().__init__(
            promoID, name, "DISCOUNT", startDate, endDate, isActive,
            discountType=discountType, discountValue=discountValue,
            targetProductID=targetProductID
        )

    def calculateDiscount(self, price):
        if self.discountType == "PERCENT":
            return price * (self.discountValue / 100)
        if self.discountType == "FIXED":
            return self.discountValue
        return 0

    def applyPromo(self, price):
        if not self.isValid():
            return price

        discount = self.calculateDiscount(price)
        return max(0, price - discount)


# ============================================================
# SUBCLASS: BuyXGetYPromo
# ============================================================
class BuyXGetYPromo(Promo):
    def __init__(
        self, promoID=None, name=None, startDate=None, endDate=None,
        isActive=1, buyQty=None, freeQty=None, buyProductID=None, freeProductID=None
    ):
        super().__init__(
            promoID, name, "BUY_X_GET_Y", startDate, endDate, isActive,
            buyQty=buyQty, freeQty=freeQty, buyProductID=buyProductID, freeProductID=freeProductID
        )

    def applyPromo(self, paidQty):
        if not self.isValid():
            return 0

        # Group size = X + Y (contoh: 2 + 1 = 3)
        group_size = self.buyQty + self.freeQty

        # Bonus = 1 free tiap group_size pembelian
        return paidQty // group_size
    
# ============================================================
# REPOSITORY: PromoRepository
# ============================================================
class PromoRepository:
    def __init__(self):
        self.conn = sqlite3.connect(getConnection())
        self.c = self.conn.cursor()
        self.createTable()

    def createTable(self):
        self.c.execute("""
            CREATE TABLE IF NOT EXISTS promo(
                promoID INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                promoType TEXT NOT NULL,
                startDate TEXT NOT NULL,
                endDate TEXT NOT NULL,
                isActive INTEGER DEFAULT 1,

                -- Discount fields
                discountType TEXT,
                discountValue FLOAT,
                targetProductID INTEGER,

                -- Buy X Get Y fields
                buyQty INTEGER,
                freeQty INTEGER,
                buyProductID INTEGER,
                freeProductID INTEGER
            )
        """)
        self.conn.commit()

    # =========================================================
    # INSERT
    # =========================================================
    def createPromo(self, promo: Promo):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO promo (
                name, promoType, startDate, endDate, isActive,
                discountType, discountValue, targetProductID, 
                buyQty, freeQty, buyProductID, freeProductID
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            promo.name,
            promo.promoType,
            promo.startDate,
            promo.endDate,
            promo.isActive,
            promo.discountType,
            promo.discountValue,
            promo.targetProductID,
            promo.buyQty,
            promo.freeQty,
            promo.buyProductID,
            promo.freeProductID
        ))

        promo_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return promo_id

    # =========================================================
    # Convert DB row → correct subclass
    # =========================================================
    def _row_to_promo(self, row):
        if not row:
            return None

        (promoID, name, promoType, startDate, endDate, isActive,
         discountType, discountValue, targetProductID, 
         buyQty, freeQty, buyProductID, freeProductID) = row

        if promoType == "DISCOUNT":
            return DiscountPromo(
                promoID, name, startDate, endDate, isActive,
                discountType, discountValue, targetProductID
            )

        if promoType == "BUY_X_GET_Y":
            return BuyXGetYPromo(
                promoID, name, startDate, endDate, isActive,
                buyQty, freeQty, buyProductID, freeProductID
            )

        return None

    # =========================================================
    # GET by ID
    # =========================================================
    def getPromoByID(self, promoID):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM promo WHERE promoID = ?
        """, (promoID,))

        row = cursor.fetchone()
        conn.close()

        return self._row_to_promo(row)

    # =========================================================
    # GET all promos
    # =========================================================
    def getAllPromos(self):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM promo")
        rows = cursor.fetchall()
        conn.close()

        return [self._row_to_promo(row) for row in rows]

    # =========================================================
    # UPDATE
    # =========================================================
    def updatePromo(self, promoID, **kwargs):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        set_clause = ", ".join(f"{key} = ?" for key in kwargs.keys())
        values = list(kwargs.values())
        values.append(promoID)

        cursor.execute(f"""
            UPDATE promo SET {set_clause} WHERE promoID = ?
        """, values)

        conn.commit()
        conn.close()

    # =========================================================
    # DELETE
    # =========================================================
    def deletePromo(self, promoID):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("DELETE FROM promo WHERE promoID = ?", (promoID,))
        conn.commit()
        conn.close()

    # =========================================================
    # COUNT
    # =========================================================
    def countPromos(self):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM promo")
        count = cursor.fetchone()[0]

        conn.close()
        return count

