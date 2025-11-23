import sqlite3
from src.model.Database import getConnection
from datetime import datetime
import json
from typing import List 

class Report:
    # ---- Konstruktor ----
    def __init__(self, reportID, dateRange: tuple, type, data: list):
        self.reportID = reportID
        self.dateRange = dateRange
        self.type = type
        self.data = data
        

class ReportRepository:
    # ---- Konstruktor ----
    def __init__(self):
        self.conn = sqlite3.connect(getConnection())
        self.c = self.conn.cursor()
        self.createTable()
        
    def createTable(self):
        self.c.execute("""
            CREATE TABLE IF NOT EXISTS Report(
                reportID INTEGER PRIMARY KEY AUTOINCREMENT,
                dateRange TEXT,
                type TEXT,
                data TEXT
            )
        """)
        self.conn.commit()
        
    def close(self):
        self.conn.close()

    # ---- Selektor ----
    def insertReport(self, report: Report):
        self.c.execute(
            "INSERT INTO Report (dateRange, type, data) VALUES (?, ?, ?)",
            (report.dateRange, report.type, report.data)
        )
        self.conn.commit()
    
    def getAll(self):
        self.c.execute("SELECT * FROM Report")
        result = self.c.fetchall()
        
        if result == []:
            return None
        
        reports = []
        for row in result:
            start, end = json.loads(row[1]),
            report = Report(
                reportID = row[0],
                dateRange = (datetime.fromisoformat(start), datetime.fromisoformat(end)),
                type = row[2],
                data = json.loads(row[3])
            )
            reports.append(report)
        return reports
    
    def getByID(self, reportID):
        self.c.execute(
            "SELECT reportID FROM Report WHERE reportID = ?",
            (reportID,)
        )
        result = self.c.fetchone()
        if result == None:
            return None
        start, end = json.loads(result[1]),
        report = Report(
            reportID = result[0],
            dateRange = (datetime.fromisoformat(start), datetime.fromisoformat(end)),
            type = result[2],
            data = json.loads(result[3])
        )
        return report
    
    def getReportID(self):
        self.c.execute("SELECT reportID FROM Report ORDER BY reportID DESC")
        result = self.c.fetchone()
        return result[0]
        
    def getDateRange(self, reportID):
        self.c.execute(
            "SELECT dateRange FROM Report WHERE reportID = ?",
            (reportID,)
        )
        result = self.c.fetchone()
        if result is None:
            return None
        start, end = json.loads(result[0])
        return (datetime.fromisoformat(start), datetime.fromisoformat(end))
        
    def getType(self, reportID):
        self.c.execute(
            "SELECT type FROM Report WHERE reportID = ?",
            (reportID,)
        )
        result = self.c.fetchone()
        if result is None:
            return None
        return result[0]
        
    def getData(self, reportID):
        self.c.execute(
            "SELECT data FROM Report WHERE reportID = ?",
            (reportID,)
        )
        result = self.c.fetchone()
        if result is None:
            return None
        return json.loads(result[0])

    
    # ---- Mutator ----
    # def setReportID():
    #     pass

    def setDateRange(self, reportID, dateRange: tuple):
        self.c.execute(
            "UPDATE Report SET dateRange = ? WHERE reportID = ?",
            (json.dumps([datetime.isoformat(dateRange[0]),datetime.isoformat(dateRange[1])]), reportID)
        )
        self.conn.commit()
        
    def setType(self, reportID, type):
        self.c.execute(
            "UPDATE Report SET type = ? WHERE reportID = ?",
            (type, reportID)
        )
        self.conn.commit()

    def setData(self, reportID, data):
        self.c.execute(
            "UPDATE Report SET data = ? WHERE reportID = ?",
            (json.dumps(data), reportID)
        )
        self.conn.commit()