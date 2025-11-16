import sqlite3
from datetime import datetime
import json

class Transaction:
    def __init__(self, transactionID, cashierID, memberID, listProduct, promoID, paymentMethod, totalPayment, date: datetime):
        self.transactionID = transactionID
        self.cashierID = cashierID
        self.memberID = memberID
        self.listProduct = listProduct
        self.promoID = promoID
        self.paymentMethod = paymentMethod
        self.totalPayment = totalPayment
        self.date = date
                
        
class TransactionRepository:
    # KONSTRUKTOR
    def __init__(self):
        self.conn = sqlite3.connect("src/Transaction.db")
        self.c = self.conn.cursor()
        self.createTable()
        
    def createTable(self):
        self.c.execute("""
            CREATE TABLE IF NOT EXISTS Transactions(
                transactionID INTEGER PRIMARY KEY AUTOINCREMENT,
                cashierID INTEGER,
                memberID INTEGER,
                listProduct TEXT,
                promoID INTEGER,
                paymentMethod TEXT,
                totalPayment INTEGER,
                date TEXT
            )
        """)
        self.conn.commit()
    
    # GETTER & SETTER SQLite
    def getAll(self):
        self.c.execute("SELECT * FROM Transactions")
        result = self.c.fetchall()
        
        if result == []:
            return None
        
        transactions = []
        for row in result:
            transaction = Transaction(
                transactionID = row[0],
                cashierID = row[1],
                memberID = row[2],
                listProduct = json.loads(row[3]),
                promoID = row[4],
                paymentMethod = row[5],
                totalPayment = row[6],
                date = datetime.fromisoformat(row[7])
            )
            transactions.append(transaction)
        return transactions
    
    def getByID(self, ID):
        self.c.execute("SELECT * FROM Transactions WHERE transactionID = ?", (ID,))
        result = self.c.fetchone()
        if result == None:
            return None
        transaction = Transaction(
        transactionID = result[0],
        cashierID = result[1],
        memberID = result[2],
        listProduct = json.loads(result[3]),
        promoID = result[4],
        paymentMethod = result[5],
        totalPayment = result[6],
        date = datetime.fromisoformat(result[7])
            )
        return transaction
    
    def insertTransaction(self, transaction: Transaction):
        self.c.execute(
            "INSERT INTO Transactions (cashierID, memberID, listProduct, promoID, paymentMethod, totalPayment, date) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (transaction.cashierID, transaction.memberID, json.dumps(transaction.listProduct), transaction.promoID, transaction.paymentMethod, transaction.totalPayment, transaction.date.isoformat())
        )
        self.conn.commit()

    # def setTransactionID(self, transactionID):
    #     pass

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



    