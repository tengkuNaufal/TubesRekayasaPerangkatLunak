import sqlite3
from src.model.database import getConnection

class Product:
    # ------------------------------
    # Constructor
    # ------------------------------
    def __init__(self, productID=None, name=None, category=None, price=None, stock=None, imgPath=None):
        self.productID = productID
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock
        self.imgPath = imgPath


class ProductRepository:
    # ------------------------------
    # DB Connection
    # ------------------------------
    def __init__(self):
        self.conn = sqlite3.connect(getConnection())
        self.c = self.conn.cursor()
        self.createTable()

    def createTable(self):
        self.c.execute("""
            CREATE TABLE IF NOT EXISTS product(
                productID INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                category TEXT,
                price FLOAT,
                stock INTEGER,
                imgPath TEXT
            )
        """)
        self.conn.commit()

    def close(self):
        self.conn.close()

    # ================================
    # GET product by ID (Q-401)
    # ================================
    def getProductByID(self, productID):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
            WHERE productID = ?
        """, (productID,))

        result = cursor.fetchone()
        conn.close()

        return Product(*result) if result else None

    # ================================
    # GET product by Name (Q-406)
    # ================================
    def getProductByName(self, name):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
            WHERE name = ?
        """, (name,))

        result = cursor.fetchone()
        conn.close()

        return Product(*result) if result else None

    # ================================
    # GET All Products
    # ================================
    def getAllProducts(self):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
        """)

        rows = cursor.fetchall()
        conn.close()

        return [Product(*row) for row in rows]
    
    def getAllProductCategories(self):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            SELECT DISTINCT category
            FROM product
        """)

        rows = cursor.fetchall()
        conn.close()

        return [row[0] for row in rows]

    # ================================
    # INSERT New Product (Q-411)
    # ================================
    def createProduct(self, product: Product):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO product (name, category, price, stock, imgPath)
            VALUES (?, ?, ?, ?, ?)
        """, (product.name, product.category, product.price, product.stock, product.imgPath))

        product_id = cursor.lastrowid  # SQLite standard way
        conn.commit()
        conn.close()

        return product_id

    # ================================
    # UPDATE Fields
    # ================================
    def updateName(self, productID, name):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("UPDATE product SET name = ? WHERE productID = ?", (name, productID))
        conn.commit()
        conn.close()

    def updateCategory(self, productID, category):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("UPDATE product SET category = ? WHERE productID = ?", (category, productID))
        conn.commit()
        conn.close()

    def updatePrice(self, productID, price):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("UPDATE product SET price = ? WHERE productID = ?", (price, productID))
        conn.commit()
        conn.close()

    def updateStock(self, productID, stock):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("UPDATE product SET stock = ? WHERE productID = ?", (stock, productID))
        conn.commit()
        conn.close()

    # ================================
    # DELETE Product
    # ================================
    def deleteProduct(self, productID):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("DELETE FROM product WHERE productID = ?", (productID,))
        conn.commit()
        conn.close()

    # ================================
    # UPDATE Multiple Fields
    # ================================
    def updateProduct(self, productID, name=None, category=None, price=None, stock=None, imgPath=None):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE product
            SET name = COALESCE(?, name),
                category = COALESCE(?, category),
                price = COALESCE(?, price),
                stock = COALESCE(?, stock),
                imgPath = COALESCE(?, imgPath)
            WHERE productID = ?
        """, (name, category, price, stock, imgPath, productID))

        conn.commit()
        conn.close()

    # ================================
    # Check Exists
    # ================================
    def productExists(self, productID):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("SELECT 1 FROM product WHERE productID = ?", (productID,))
        exists = cursor.fetchone() is not None

        conn.close()
        return exists

    # ================================
    # Search by keyword
    # ================================
    def searchProducts(self, keyword):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
            WHERE name LIKE ? OR category LIKE ?
        """, (f"%{keyword}%", f"%{keyword}%"))

        rows = cursor.fetchall()
        conn.close()

        return [Product(*row) for row in rows]

    # ================================
    # Get by Category
    # ================================
    def getProductsByCategory(self, category):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
            WHERE category = ?
        """, (category,))

        rows = cursor.fetchall()
        conn.close()

        return [Product(*row) for row in rows]

    # ================================
    # Count Products
    # ================================
    def countProducts(self):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM product")
        count = cursor.fetchone()[0]

        conn.close()
        return count

    # ================================
    # Set Image Path
    # ================================
    def setImagePath(self, productID, imgPath):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()

        cursor.execute("UPDATE product SET imgPath = ? WHERE productID = ?", (imgPath, productID))

        conn.commit()
        conn.close()

