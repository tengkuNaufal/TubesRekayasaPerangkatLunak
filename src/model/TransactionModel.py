import sqlite3
from src.model.Database import getConnection
from datetime import datetime
import json
from typing import List 

class Transaction:
    def __init__(self, transactionID, cashierID, memberID, listProduct: List[int], promoID, paymentMethod, totalPayment, date: datetime):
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
        self.conn = sqlite3.connect(getConnection())
        self.conn = sqlite3.connect(getConnection())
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
                totalPayment FLOAT,
                date TEXT
            )
        """)
        self.conn.commit()
        
    def close(self):
        self.conn.close()
    
    # GETTER & SETTER
    def insertTransaction(self, transaction: Transaction):
        self.c.execute(
            "INSERT INTO Transactions (cashierID, memberID, listProduct, promoID, paymentMethod, totalPayment, date) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (transaction.cashierID, transaction.memberID, json.dumps(transaction.listProduct), transaction.promoID, transaction.paymentMethod, transaction.totalPayment, transaction.date.isoformat())
        )
        self.conn.commit()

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
    
    def getByDateRange(self, startDate: datetime, endDate: datetime):
        self.c.execute(
            "SELECT listProduct, totalPayment, date, memberID FROM Transactions WHERE date BETWEEN ? AND ?",
            (startDate.isoformat(), endDate.isoformat())
        )
        rows = self.c.fetchall()
        datas = []
        for row in rows:
            data = (
                json.loads(row[0]),
                row[1],
                datetime.fromisoformat(row[2]),
                row[3]
            )
            datas.append(data)
        return datas

    # def setTransactionID(self, transactionID):
    #     pass

    def getCashier(self, transactionID):
        self.c.execute(
            "SELECT cashierID FROM Transactions WHERE transactionID = ?",
            (transactionID,)
        )
        row = self.c.fetchone()
        if row is None:
            return None
        return row[0]

    def setCashier(self, transactionID, cashierID):
        self.c.execute(
            "UPDATE Transactions SET cashierID = ? WHERE transactionID = ?",
            (cashierID, transactionID)
        )
        self.conn.commit()

    def getListProduct(self, transactionID):
        self.c.execute(
            "SELECT listProduct FROM Transactions WHERE transactionID = ?",
            (transactionID,)
        )
        row = self.c.fetchone()
        if row is None:
            return None
        return json.loads(row[0])

    def setListProduct(self, transactionID, ListProduct):
        self.c.execute(
            "UPDATE Transactions SET listProduct = ? WHERE transactionID = ?",
            (json.dumps(ListProduct), transactionID)
        )
        self.conn.commit()

    def getPromo(self, transactionID):
        self.c.execute(
            "SELECT promoID FROM Transactions WHERE transactionID = ?",
            (transactionID,)
        )
        row = self.c.fetchone()
        if row is None:
            return None
        return row[0]

    def setPromo(self, transactionID, promoID):
        self.c.execute(
            "UPDATE Transactions SET promoID = ? WHERE transactionID = ?",
            (promoID, transactionID)
        )
        self.conn.commit()

    def getTotalPayment(self, transactionID):
        self.c.execute(
            "SELECT totalPayment FROM Transactions WHERE transactionID = ?",
            (transactionID,)
        )
        row = self.c.fetchone()
        if row is None:
            return None
        return row[0]

    def setTotalPayment(self, transactionID, totalPayment):
        self.c.execute(
            "UPDATE Transactions SET totalPayment = ? WHERE transactionID = ?",
            (totalPayment, transactionID)
        )
        self.conn.commit()

    def getDate(self, transactionID):
        self.c.execute(
            "SELECT date FROM Transactions WHERE transactionID = ?",
            (transactionID,)
        )
        row = self.c.fetchone()
        if row is None:
            return None
        return datetime.fromisoformat(row[0])
    
    def setDate(self, transactionID, date: datetime):
        self.c.execute(
            "UPDATE Transactions SET date = ? WHERE transactionID = ?",
            (date.isoformat(), transactionID)
        )
        self.conn.commit()

    # def swapTransactionID(self, t1, t2):

    