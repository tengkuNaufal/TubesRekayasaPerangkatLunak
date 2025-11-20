from model.ReportModel import Report, ReportRepository
from controller import TransactionController
from datetime import datetime, timedelta
import calendar

class ReportController:
    
    @staticmethod
    def generateReport(dateRange, type):
        r = Report(None, dateRange, type, None)
        # r.data = getDataForReport(dateRange)
        return r
    
    @staticmethod
    def exportReport(report):
        ReportRepository.insertReport(report)

    @staticmethod
    def getReportData(reportID):
        return ReportRepository.getByID(reportID)
    
    @staticmethod
    def getDataByDate(dateRange: tuple):
        # return TransactionController.getTransactionData(dateRange[0], dateRange[1])
        return []

    @staticmethod
    def getTodayData():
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

    @staticmethod
    def getXDayAgoData(x: int):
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

    @staticmethod
    def getThisWeekData():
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

    @staticmethod
    def getXWeekAgoData(x: int):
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

    @staticmethod
    def getThisMonthData():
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

    @staticmethod
    def getXMonthAgoData(x: int):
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

    @staticmethod
    def getThisYearData():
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

    @staticmethod
    def getXYearAgoData(x: int):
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

    # @staticmethod
    # def summarizeReport(reportID):
    #     pass

