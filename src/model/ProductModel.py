import sqlite3
from model.database import getConnection

class Product:
    # ------------------------------
    # Constructor
    # ------------------------------
    def __init__(self, productID=None, name=None, category=None, price=None, stock=None):
        self.productID = productID
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    # ------------------------------
    # DB Connection
    # ------------------------------
    def get_connection(self):
        return sqlite3.connect(getConnection())

    # ================================
    # GET product by ID (Q-401)
    # ================================
    def getProductByID(self, productID):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = """
        SELECT productID, name, category, price, stock
        FROM product
        WHERE productID = ?
        """

        cursor.execute(query, (productID,))
        result = cursor.fetchone()

        conn.close()

        if result:
            return Product(*result)
        return None

    # ================================
    # GET product by Name (Q-406)
    # ================================
    def getProductByName(self, name):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = """
        SELECT productID, name, category, price, stock
        FROM product
        WHERE name = ?
        """

        cursor.execute(query, (name,))
        result = cursor.fetchone()

        conn.close()

        if result:
            return Product(*result)
        return None

    # ================================
    # GET All Products (custom)
    # ================================
    def getAllProducts(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = """
        SELECT productID, name, category, price, stock
        FROM product
        """

        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()

        return [Product(*row) for row in rows]

    # ================================
    # INSERT New Product (Q-411)
    # ================================
    def createProduct(self, name, category, price, stock):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO product (name, category, price, stock)
        VALUES (?, ?, ?, ?)
        RETURNING productID
        """

        cursor.execute(query, (name, category, price, stock))
        product_id = cursor.fetchone()[0]

        conn.commit()
        conn.close()

        return product_id

    # ================================
    # UPDATE Name (Q-407)
    # ================================
    def updateName(self, productID, name):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = "UPDATE product SET name = ? WHERE productID = ?"
        cursor.execute(query, (name, productID))

        conn.commit()
        conn.close()

    # ================================
    # UPDATE Category (Q-408)
    # ================================
    def updateCategory(self, productID, category):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = "UPDATE product SET category = ? WHERE productID = ?"
        cursor.execute(query, (category, productID))

        conn.commit()
        conn.close()

    # ================================
    # UPDATE Price (Q-409)
    # ================================
    def updatePrice(self, productID, price):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = "UPDATE product SET price = ? WHERE productID = ?"
        cursor.execute(query, (price, productID))

        conn.commit()
        conn.close()

    # ================================
    # UPDATE Stock (Q-410)
    # ================================
    def updateStock(self, productID, stock):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = "UPDATE product SET stock = ? WHERE productID = ?"
        cursor.execute(query, (stock, productID))

        conn.commit()
        conn.close()

    # ================================
    # DELETE Product
    # ================================
    def deleteProduct(self, productID):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = "DELETE FROM product WHERE productID = ?"
        cursor.execute(query, (productID,))

        conn.commit()
        conn.close()

    def updateProduct(self, productID, name=None, category=None, price=None, stock=None):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE product
        SET name = COALESCE(?, name),
            category = COALESCE(?, category),
            price = COALESCE(?, price),
            stock = COALESCE(?, stock)
        WHERE productID = ?
        """

        cursor.execute(query, (name, category, price, stock, productID))
        conn.commit()
        conn.close()
    
    def productExists(self, productID):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT 1 FROM product WHERE productID = ?", (productID,))
        exists = cursor.fetchone() is not None

        conn.close()
        return exists

    def searchProducts(self, keyword):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = """
        SELECT productID, name, category, price, stock
        FROM product
        WHERE name LIKE ? OR category LIKE ?
        """

        cursor.execute(query, (f"%{keyword}%", f"%{keyword}%"))
        rows = cursor.fetchall()
        conn.close()

        return [Product(*row) for row in rows]
    
    def getProductsByCategory(self, category):
        conn = self.get_connection()
        cursor = conn.cursor()

        query = """
        SELECT productID, name, category, price, stock
        FROM product
        WHERE category = ?
        """

        cursor.execute(query, (category,))
        rows = cursor.fetchall()
        conn.close()

        return [Product(*row) for row in rows]
    
    def countProducts(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM product")
        count = cursor.fetchone()[0]

        conn.close()
        return count




