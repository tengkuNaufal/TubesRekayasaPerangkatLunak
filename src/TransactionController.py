from datetime import datetime
import json

from Transaction import Transaction
from Transaction import TransactionRepository

class TransactionController:
    
    @staticmethod
    def createTransaction(cashierID, memberID, listProduct, promoID, paymentMethod, totalPayment):
        t = Transaction(None, cashierID, memberID, listProduct, promoID, paymentMethod, totalPayment, datetime.now().replace(microsecond=0))
        repo = TransactionRepository()
        repo.insertTransaction(t)
        repo.close()
    
    @staticmethod
    def showf(transaction: Transaction):
        return (transaction.transactionID,
                transaction.cashierID,
                transaction.memberID,
                transaction.listProduct,
                transaction.promoID,
                transaction.paymentMethod,
                transaction.totalPayment,
                transaction.date.isoformat(sep=' '))
        
    @staticmethod
    def addItemToTransaction():
        pass

    @staticmethod
    def deleteItemFromTransaction():
        pass

    @staticmethod
    def applyPromo():
        pass

    @staticmethod
    def finalizeTransaction():
        pass

