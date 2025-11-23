from model.ReportModel import Report, ReportRepository
from controller.TransactionController import TransactionController
from datetime import datetime, timedelta
import calendar

class ReportController:
    def __init__(self):
        self.repo = ReportRepository()

    def generateReport(self, type):
        dateRange = None
        if (type == "today"):
            get
        r = Report(None, dateRange, type, None)
        r.data = self.getDataByDate(dateRange)
        return r
    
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
        pass

    def getDataForEachProduct(self, data: list):
        pass

    def getDataForEachDay(self, data: list, dateRange: tuple):
        pass

    def convertData(self, data):
        return []

    def summarizeReport(self, type):
        report = self.generateReport(type)
        data = self.convertData(report.data)
        categories = self.getDataForEachCategory(data)
        products = self.getDataForEachProduct(data)
        days = self.getDataForEachDay(data)
        #self.view.displayReport

