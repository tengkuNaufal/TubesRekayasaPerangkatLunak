import sqlite3
from src.model.Database import getConnection
from datetime import datetime
import json

class Receipt:
    def __init__(self, receiptID, transactionID, listProduct, totalPrice, paymentMethod, printDate: datetime):
        self.receiptID = receiptID
        self.transactionID = transactionID
        self.listProduct = listProduct
        self.totalPrice = totalPrice
        self.paymentMethod = paymentMethod
        self.printDate = printDate
 
    
class ReceiptRepository:
    # KONSTRUKTOR
    def __init__(self):
        self.conn = sqlite3.connect(getConnection())
        self.c = self.conn.cursor()
        self.createTable()
        
    def createTable(self):
        self.c.execute("""
            CREATE TABLE IF NOT EXISTS Receipt(
                receiptID INTEGER PRIMARY KEY AUTOINCREMENT,
                transactionID INTEGER,
                listProduct TEXT,
                totalPrice FLOAT,
                paymentMethod TEXT,
                printDate TEXT
            )
        """)
        self.conn.commit()
        
    def close(self):
        self.conn.close()
    
    # GETTER & SETTER
    def insertReceipt(self, receipt: Receipt):
        self.c.execute(
            "INSERT INTO Receipt (transactionID, listProduct, totalPrice, paymentMethod, printDate) VALUES (?, ?, ?, ?, ?)",
            (receipt.transactionID, json.dumps(receipt.listProduct), receipt.totalPrice, receipt. paymentMethod, receipt.printDate.isoformat(sep = ' '))
        )
        self.conn.commit()
    
    def getAll(self):
        self.c.execute("SELECT * FROM Receipt")
        result = self.c.fetchall()
        
        if result == []:
            return None
        
        receipts = []
        for row in result:
            rec = Receipt(
                receiptID = row[0],
                transactionID = row[1],
                listProduct = json.loads(row[2]),
                totalPrice = row[3],
                paymentMethod = row[4],
                printDate = datetime.fromisoformat(row[5])
            )
            receipts.append(rec)
        return receipts
        
    def getByID(self, receiptID):
        self.c.execute("SELECT * FROM Receipt WHERE receiptID = ?", (receiptID,))
        result = self.c.fetchone()
        if result == None:
            return None
        rec = Receipt(
            receiptID = result[0],
            transactionID = result[1],
            listProduct = json.loads(result[2]),
            totalPrice = result[3],
            paymentMethod = result[4],
            printDate = datetime.fromisoformat(result[5])
        )
        return rec
    
    def getReceiptID(self):
        self.c.execute("SELECT receiptID FROM Receipt ORDER BY receiptID DESC")
        row = self.c.fetchone
        return row[0]

    # def setReceiptID(self, receiptID):
    #     pass

    def getTransactionID(self, receiptID):
        self.c.execute(
            "SELECT transactionID FROM Receipt WHERE receiptID = ?",
            (receiptID,)
        )
        row = self.c.fetchone
        if row is None:
            return None
        return row[0]

    def setTransactionID(self, receiptID, transactionID):
        self.c.execute(
            "UPDATE Receipt SET transactionID = ? WHERE receiptID = ?",
            (transactionID, receiptID)
        )
        self.conn.commit()

    def getListProduct(self, receiptID):
        self.c.execute(
            "SELECT listProduct FROM Receipt WHERE receiptID = ?",
            (receiptID,)
        )
        row = self.c.fetchone
        if row is None:
            return None
        return row[0]

    def setListProduct(self, receiptID, listProduct):
        self.c.execute(
            "UPDATE Receipt SET listProduct = ? WHERE receiptID = ?",
            (listProduct, receiptID)
        )
        self.conn.commit()

    def getTotalPayment(self, receiptID):
        self.c.execute(
            "SELECT totalPayment FROM Receipt WHERE receiptID = ?",
            (receiptID,)
        )
        row = self.c.fetchone
        if row is None:
            return None
        return row[0]

    def setTotalPayment(self, receiptID, totalPayment):
        self.c.execute(
            "UPDATE Receipt SET totalPayment = ? WHERE receiptID = ?",
            (totalPayment, receiptID)
        )
        self.conn.commit()

    def getPrintDate(self, receiptID):
        self.c.execute(
            "SELECT printDate FROM Receipt WHERE receiptID = ?",
            (receiptID,)
        )
        row = self.c.fetchone
        if row is None:
            return None
        return row[0]

    def setPrintDate(self, receiptID, printDate):
        self.c.execute(
            "UPDATE Receipt SET printDate = ? WHERE receiptID = ?",
            (printDate, receiptID)
        )
        self.conn.commit()