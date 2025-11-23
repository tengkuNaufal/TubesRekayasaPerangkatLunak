import sqlite3
from src.model.Database import getConnection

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
        self.c.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
            WHERE productID = ?
        """, (productID,))

        result = self.c.fetchone()

        return Product(*result) if result else None

    # ================================
    # GET product by Name (Q-406)
    # ================================
    def getProductByName(self, name):
        self.c.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
            WHERE name = ?
        """, (name,))

        result = self.c.fetchone()

        return Product(*result) if result else None

    # ================================
    # GET All Products
    # ================================
    def getAllProducts(self):
        self.c.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
        """)

        rows = self.c.fetchall()

        return [Product(*row) for row in rows]
    
    def getAllProductCategories(self):
        self.c.execute("""
            SELECT DISTINCT category
            FROM product
        """)

        rows = self.c.fetchall()

        return [row[0] for row in rows]

    # ================================
    # INSERT New Product (Q-411)
    # ================================
    def createProduct(self, product: Product):
        self.c.execute("""
            INSERT INTO product (name, category, price, stock, imgPath)
            VALUES (?, ?, ?, ?, ?)
        """, (product.name, product.category, product.price, product.stock, product.imgPath))

        product_id = self.c.lastrowid  # SQLite standard way
        self.conn.commit()

        return product_id

    # ================================
    # UPDATE Fields
    # ================================
    def updateName(self, productID, name):
        self.c.execute("UPDATE product SET name = ? WHERE productID = ?", (name, productID))
        self.conn.commit()

    def updateCategory(self, productID, category):
        self.c.execute("UPDATE product SET category = ? WHERE productID = ?", (category, productID))
        self.conn.commit()

    def updatePrice(self, productID, price):
        self.c.execute("UPDATE product SET price = ? WHERE productID = ?", (price, productID))
        self.conn.commit()

    def updateStock(self, productID, stock):
        self.c.execute("UPDATE product SET stock = ? WHERE productID = ?", (stock, productID))
        self.conn.commit()

    # ================================
    # DELETE Product
    # ================================
    def deleteProduct(self, productID):
        self.c.execute("DELETE FROM product WHERE productID = ?", (productID,))
        self.conn.commit()

    # ================================
    # UPDATE Multiple Fields
    # ================================
    def updateProduct(self, productID, name=None, category=None, price=None, stock=None, imgPath=None):
        self.c.execute("""
            UPDATE product
            SET name = COALESCE(?, name),
                category = COALESCE(?, category),
                price = COALESCE(?, price),
                stock = COALESCE(?, stock),
                imgPath = COALESCE(?, imgPath)
            WHERE productID = ?
        """, (name, category, price, stock, imgPath, productID))

        self.conn.commit()

    # ================================
    # Check Exists
    # ================================
    def productExists(self, productID):
        self.c.execute("SELECT 1 FROM product WHERE productID = ?", (productID,))
        exists = self.c.fetchone() is not None

        return exists

    # ================================
    # Search by keyword
    # ================================
    def searchProducts(self, keyword):
        self.c.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
            WHERE name LIKE ? OR category LIKE ?
        """, (f"%{keyword}%", f"%{keyword}%"))

        rows = self.c.fetchall()

        return [Product(*row) for row in rows]

    # ================================
    # Get by Category
    # ================================
    def getProductsByCategory(self, category):
        self.c.execute("""
            SELECT productID, name, category, price, stock, imgPath
            FROM product
            WHERE category = ?
        """, (category,))

        rows = self.c.fetchall()

        return [Product(*row) for row in rows]

    # ================================
    # Count Products
    # ================================
    def countProducts(self):
        self.c.execute("SELECT COUNT(*) FROM product")
        count = self.c.fetchone()[0]

        return count

    # ================================
    # Set Image Path
    # ================================
    def setImagePath(self, productID, imgPath):
        self.c.execute("UPDATE product SET imgPath = ? WHERE productID = ?", (imgPath, productID))

        self.conn.commit()

