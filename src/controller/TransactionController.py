from datetime import datetime
import json
from typing import List

from model.TransactionModel import Transaction
from model.TransactionModel import TransactionRepository

class TransactionController:
    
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
    def createTransaction():
        t = Transaction(None, None, None, [], None, None, 0, None)
        return t
    
    @staticmethod
    def addItemToTransaction(transaction: Transaction, itemID):
        transaction.listProduct.append(itemID)
        # transaction.totalPayment += productRepo.getPrice(itemID)

    @staticmethod
    def deleteItemFromTransaction(transaction: Transaction, itemID):
        transaction.listProduct.remove(itemID)
        # transaction.totalPayment -= productRepo.getPrice(itemID)
        
    @staticmethod
    def resetItemInTransaction(transaction: Transaction):
        transaction.listProduct.clear()
        transaction.totalPayment = 0

    @staticmethod
    def applyPromo(transaction: Transaction, promoID):
        transaction.promoID = promoID
        # transaction.totalPayment = promoController.applyPromo(transaction, promoID)

    @staticmethod
    def finalizeTransaction(cashierID, memberID, listProduct, promoID, paymentMethod, totalPayment):
        transaction = Transaction(None, cashierID, memberID, listProduct, promoID, paymentMethod, totalPayment, datetime.now().replace(microsecond=0))
    # def finalizeTransaction(transaction: Transaction):
    #     transaction.cashierID = getCashier
    #     transaction.memberID = getMember
    #     promoID = getPromo
    #     TransactionController.applyPromo(transaction, promoID)
    #     transaction.paymentMethod = getPaymentMethod
    #     transaction.date = datetime.now().replace(microsecond=0)
        
        repo = TransactionRepository()
        repo.insertTransaction(transaction)
        repo.close()
        
    # @staticmethod
    # def countProduct(transaction, productID):
    
    # @staticmethod
    # def sortProduct(transaction):
        
    # @staticmethod
    # def listProductWithCount(transaction):

