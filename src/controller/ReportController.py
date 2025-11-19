from model.ReportModel import Report, ReportRepository
from controller import TransactionController
from datetime import datetime, timedelta
from calendar import Calendar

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
        start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        end = start.replace(
            hour=datetime.max.hour,
            minute=datetime.max.minute,
            second=datetime.max.second,
            microsecond=datetime.max.microsecond
            )
        print(end.isoformat())
        return ReportController.getDataByDate((start, end))

    @staticmethod
    def getXDayAgoData(x: int):
        start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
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
        pass

    @staticmethod
    def getXWeekAgoData(x: int):
        pass

    @staticmethod
    def getThisMonthData():
        pass

    @staticmethod
    def getXMonthAgoData(x: int):
        pass

    @staticmethod
    def getThisYearData():
        pass

    @staticmethod
    def getXYearAgoData(x: int):
        pass

    # @staticmethod
    # def summarizeReport(reportID):
    #     pass

