from model.ReportModel import Report
from model.ReportModel import ReportRepository
from controller import TransactionController

class ReportController:
    
    @staticmethod
    def generateReport(dateRange, type):
        r = Report(None, dateRange, type, None)
        # r.data = getDataForReport(dateRange)
        return r
    
    # @staticmethod
    # def getDataForReport():
    #     return TransactionController.getTransactionData(dateRange[0], dateRange[1])

    @staticmethod
    def getReportData(reportID):
        return ReportRepository.getByID(reportID)

    # @staticmethod
    # def summarizeReport(reportID):
    #     pass

    @staticmethod
    def exportReport(report):
        ReportRepository.insertReport(report)


