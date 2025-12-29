import sqlite3
from src.model.Database import getConnection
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
            promoID, name, "buyXGetY", startDate, endDate, isActive,
            buyQty=buyQty, freeQty=freeQty, buyProductID=buyProductID, freeProductID=freeProductID
        )

    def applyPromo(self, totalQty):
        """Calculate free items based on total quantity.
        
        For Buy X Get Y promo (e.g., Buy 2 Get 1):
        - groupSize = buyQty + freeQty (e.g., 2+1=3)
        - Every complete group gives freeQty free items
        - Remainder items only give free if > buyQty
        
        Examples for Buy 2 Get 1:
        - qty=2: paid=2, free=0
        - qty=3: paid=2, free=1
        - qty=4: paid=3, free=1
        - qty=5: paid=4, free=1
        - qty=6: paid=4, free=2
        """
        if not self.isValid():
            return 0
        
        groupSize = self.buyQty + self.freeQty
        completeGroups = totalQty // groupSize
        remainder = totalQty % groupSize
        
        # Free items from complete groups + extra free from remainder (if remainder > buyQty)
        freeItems = (completeGroups * self.freeQty) + max(0, remainder - self.buyQty)
        return freeItems
    
    def calculatePaidQty(self, totalQty):
        """Calculate how many items need to be paid based on total quantity."""
        if not self.isValid():
            return totalQty
        
        freeItems = self.applyPromo(totalQty)
        return totalQty - freeItems
    
# ============================================================
# REPOSITORY: PromoRepository
# ============================================================
class PromoRepository:
    def __init__(self):
        self.conn = sqlite3.connect(getConnection())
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
        
    def close(self):
        self.conn.close()

    # =========================================================
    # INSERT
    # =========================================================
    def createPromo(self, promo: Promo):
        self.c.execute("""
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

        promoID = self.c.lastrowid
        self.conn.commit()
        return promoID

    # =========================================================
    # Convert DB row → correct subclass
    # =========================================================
    def _rowToPromo(self, row):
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

        if promoType == "buyXGetY":
            return BuyXGetYPromo(
                promoID, name, startDate, endDate, isActive,
                buyQty, freeQty, buyProductID, freeProductID
            )

        return None

    # =========================================================
    # GET by ID
    # =========================================================
    def getPromoByID(self, promoID):
        self.c.execute("""
            SELECT * FROM promo WHERE promoID = ?
        """, (promoID,))

        row = self.c.fetchone()

        return self._rowToPromo(row)

    # =========================================================
    # GET all promos
    # =========================================================
    def getAllPromos(self):
        self.c.execute("SELECT * FROM promo")
        rows = self.c.fetchall()

        return [self._rowToPromo(row) for row in rows]

    # =========================================================
    # UPDATE
    # =========================================================
    def updatePromo(self, promoID, **kwargs):
        setClause = ", ".join(f"{key} = ?" for key in kwargs.keys())
        values = list(kwargs.values())
        values.append(promoID)

        self.c.execute(f"""
            UPDATE promo SET {setClause} WHERE promoID = ?
        """, values)

        self.conn.commit()

    # =========================================================
    # DELETE
    # =========================================================
    def deletePromo(self, promoID):
        self.c.execute("DELETE FROM promo WHERE promoID = ?", (promoID,))
        self.conn.commit()

    # =========================================================
    # COUNT
    # =========================================================
    def countPromos(self):
        self.c.execute("SELECT COUNT(*) FROM promo")
        count = self.c.fetchone()[0]

        return count

