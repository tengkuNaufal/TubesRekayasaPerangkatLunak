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
    
    # @staticmethod
    # def getDataByDate():
    #     return TransactionController.getTransactionData(dateRange[0], dateRange[1])

    @staticmethod
    def getTodayData():
        pass

    @staticmethod
    def getXDayAgoData(x: int):
        pass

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

