import sqlite3
import datetime

class Transaction:
    # KONSTRUKTOR
    def __init__(self):
        self.conn = sqlite3.connect("Transaction.db")
        self.c = self.conn.cursor()
        self.createTable()
        
    def createTable(self):
        self.c.execute("""
            CREATE TABLE IF NOT EXISTS Transactions(
                transactionID INTEGER PRIMARY KEY AUTOINCREMENT,
                cashierID INTEGER,
                memberID INTEGER,
                promoID INTEGER,
                transactionDate TEXT,
                paymentMethod TEXT,
                totalPayment INTEGER
            )
        """)
        self.conn.commit()
    
    # GETTER & SETTER SQLite
    def insertTransaction(self, cashierID, memberID, promoID, transactionDate, paymentMethod, totalPayment):
        self.c.execute(
            "INSERT INTO Transactions (cashierID, memberID, promoID, transactionDate, paymentMethod, totalPayment) VALUES (?, ?, ?, ?, ?, ?)",
            (cashierID, memberID, promoID, transactionDate, paymentMethod, totalPayment)
        )
        self.conn.commit()
        self.c.execute("SELECT * FROM Transactions")
        print(self.c.fetchall())

    def setTransactionID(self, transactionID):
        pass

    def getCashier(self):
        pass

    def setCashier(self, cashier):
        pass

    def getListProduct(self):
        pass

    def setListProduct(self, ListProduct):
        pass

    def getPromo(self):
        pass

    def setPromo(self, promo):
        pass

    def getTotalPayment(self):
        pass

    def setTotalPayment(self, totalPayment):
        pass

    def getDate(self):
        pass

    def setDate(self, date):
        pass



    