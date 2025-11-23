from model.ReportModel import Report, ReportRepository
from model.ProductModel import Product, ProductRepository
from controller.TransactionController import TransactionController
from datetime import datetime, timedelta
import calendar

class ReportController:
    def __init__(self):
        self.repo = ReportRepository()
        self.repoProduct = ProductRepository()

    def generateReport(self, type: str):
        if "day" in type:
            parts = type.split(",")
            if len(parts) == 1:
                return self.getTodayData().replace(type=type)
            else:
                return self.getXDayAgoData(parts[1]).replace(type=type)
        elif "week" in type:
            parts = type.split(",")
            if len(parts) == 1:
                return self.getThisWeekData().replace(type=type)
            else:
                return self.getXWeekAgoData(parts[1]).replace(type=type)
        elif "month" in type:
            parts = type.split(",")
            if len(parts) == 1:
                return self.getThisMonthData().replace(type=type)
            else:
                return self.getXMonthAgoData(parts[1]).replace(type=type)
        elif "years" in type:
            parts = type.split(",")
            if len(parts) == 1:
                return self.getThisYearData().replace(type=type)
            else:
                return self.getXYearAgoData(parts[1]).replace(type=type)
        return None
    
    def exportReport(self, report):
        self.repo.insertReport(report)

    def getReportData(self, reportID):
        return self.repo.getByID(reportID)
    
    def getAllReportData(self):
        return self.repo.getAll()
    
    def getDataByDate(self, dateRange: tuple):
        return TransactionController.getDataForReport(dateRange[0], dateRange[1])

    def getTodayData(self):
        start = datetime.now().replace(
            hour=datetime.min.hour,
            minute=datetime.min.minute,
            second=datetime.min.second,
            microsecond=datetime.min.microsecond
        )
        end = start.replace(
            hour=datetime.max.hour,
            minute=datetime.max.minute,
            second=datetime.max.second,
            microsecond=datetime.max.microsecond
        )
        return ReportController.getDataByDate((start, end))

    def getXDayAgoData(self, x: int):
        start = datetime.now().replace(
            hour=datetime.min.hour,
            minute=datetime.min.minute,
            second=datetime.min.second,
            microsecond=datetime.min.microsecond
        )
        start = start - timedelta(days=x)
        end = start.replace(
            hour=datetime.max.hour,
            minute=datetime.max.minute,
            second=datetime.max.second,
            microsecond=datetime.max.microsecond
        )
        return ReportController.getDataByDate((start, end))

    def getThisWeekData(self):
        start = start = datetime.now().replace(
            hour=datetime.min.hour,
            minute=datetime.min.minute,
            second=datetime.min.second,
            microsecond=datetime.min.microsecond
        )
        start = start - timedelta(days=start.weekday())
        end = start.replace(
            hour=datetime.max.hour,
            minute=datetime.max.minute,
            second=datetime.max.second,
            microsecond=datetime.max.microsecond
        )
        end = end + timedelta(days=6)
        return ReportController.getDataByDate((start, end))

    def getXWeekAgoData(self, x: int):
        start = start = datetime.now().replace(
            hour=datetime.min.hour,
            minute=datetime.min.minute,
            second=datetime.min.second,
            microsecond=datetime.min.microsecond
        )
        start = start - timedelta(days=start.weekday())
        start = start - timedelta(days=7)*x
        end = start.replace(
            hour=datetime.max.hour,
            minute=datetime.max.minute,
            second=datetime.max.second,
            microsecond=datetime.max.microsecond
        )
        end = end + timedelta(days=6)
        return ReportController.getDataByDate((start, end))

    def getThisMonthData(self):
        start = datetime.now().replace(
            day=datetime.min.day,
            hour=datetime.min.hour,
            minute=datetime.min.minute,
            second=datetime.min.second,
            microsecond=datetime.min.microsecond
        )
        end = start.replace(
            day=calendar.monthrange(start.year, start.month)[1],
            hour=datetime.max.hour,
            minute=datetime.max.minute,
            second=datetime.max.second,
            microsecond=datetime.max.microsecond
        )
        return ReportController.getDataByDate((start, end))

    def getXMonthAgoData(self, x: int):
        start = datetime.now().replace(
            day=datetime.min.day,
            hour=datetime.min.hour,
            minute=datetime.min.minute,
            second=datetime.min.second,
            microsecond=datetime.min.microsecond
        )
        month = start.month
        year = start.year
        while month <= x:
            month += 12
            year -= 1
        month -= x
        start = start.replace(year=year, month=month)
        end = start.replace(
            day=calendar.monthrange(start.year, start.month)[1],
            hour=datetime.max.hour,
            minute=datetime.max.minute,
            second=datetime.max.second,
            microsecond=datetime.max.microsecond
        )
        return ReportController.getDataByDate((start, end))

    def getThisYearData(self):
        start = datetime.now().replace(
            month=datetime.min.month,
            day=datetime.min.day,
            hour=datetime.min.hour,
            minute=datetime.min.minute,
            second=datetime.min.second,
            microsecond=datetime.min.microsecond
        )
        end = start.replace(
            month=datetime.max.month,
            day=calendar.monthrange(start.year, datetime.max.month)[1],
            hour=datetime.max.hour,
            minute=datetime.max.minute,
            second=datetime.max.second,
            microsecond=datetime.max.microsecond
        )
        return ReportController.getDataByDate((start, end))

    def getXYearAgoData(self, x: int):
        start = datetime.now().replace(
            month=datetime.min.month,
            day=datetime.min.day,
            hour=datetime.min.hour,
            minute=datetime.min.minute,
            second=datetime.min.second,
            microsecond=datetime.min.microsecond
        )
        start = start.replace(year = start.year - x)
        end = start.replace(
            month=datetime.max.month,
            day=calendar.monthrange(start.year, datetime.max.month)[1],
            hour=datetime.max.hour,
            minute=datetime.max.minute,
            second=datetime.max.second,
            microsecond=datetime.max.microsecond
        )
        return ReportController.getDataByDate((start, end))

    # total per category
    # total per product
    # total per day
    
    def getDataForEachCategory(self, data: list):
        categories = [] #(qty, cat)
        for row in data:
            found = False
            catIndex = 0
            for cat in categories:
                catIndex += 1
                if cat[1] == row[3]:
                    found = True
                    break
            if found == False:
                categories.append((row[3], row[1]))
            else:
                categories[catIndex][0] += row[1]
        return categories

    def getDataForEachProduct(self, data: list):
        products = [] #(qty, product)
        for row in data:
            found = False
            catIndex = 0
            for cat in products:
                catIndex += 1
                if cat[1] == row[2]:
                    found = True
                    break
            if found == False:
                products.append((row[2], row[1]))
            else:
                products[catIndex][0] += row[1]
        return products

    def getDataForEachDay(self, data: list, dateRange: tuple):
        todays = [] # (date, count, revenue)
        dayCount = (dateRange[1] - dateRange[0]).days
        for i in range(dayCount):
            todays.append((dateRange[0] + timedelta(days=i)), 0, 0)
        for row in data:
            i = (row[2].date - dateRange[0].date).days
            itemCount = 0
            for item in row[0]:
                itemCount += item[2]
            todays[i][1] += itemCount
            todays[i][2] += row[1]
        return todays

    def loadProductData(self):
        return self.repoProduct.getAllProducts()
    
    def convertData(self, data):
        newData = [] # (id, qty, name, cat)
        product = self.loadProductData()
        transactions = []
        for transaction in data:
            items = []
            isFirst = True
            prev = transaction[0]
            for item in transaction:
                if prev == item and isFirst == False:
                    continue
                else:
                    isFirst == False
                    items.append((item, self.countProductQty(transaction, item), product[item-1][1], product[item-1][2]))
            transactions.append(items)
        return transactions

        return newData
    
    def countProductQty(self, list, ID):
        qty = 0
        for item in list:
            if item[0] == ID:
                qty += 1
        return qty

    def summarizeReport(self, type):
        report = self.generateReport(type)
        report.data[0] = self.convertData(report.data)
        categories = self.getDataForEachCategory(report.data[0])
        products = self.getDataForEachProduct(report.data[0])
        days = self.getDataForEachDay(report.data)
        #self.view.displayReport

