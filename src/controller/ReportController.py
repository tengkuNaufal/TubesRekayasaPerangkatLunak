from src.model.ReportModel import Report, ReportRepository
from src.model.ProductModel import Product, ProductRepository
from src.model.TransactionModel import TransactionRepository
from src.model.MemberModel import MemberRepository
from datetime import datetime, timedelta
import calendar

class ReportController:
    def __init__(self):
        self.repo = ReportRepository()
        self.repoProduct = ProductRepository()
        self.repoTransaction = TransactionRepository()
        self.repoMember = MemberRepository()

    def generateReport(self, type: str):
        dateRange = self.getDateRangeByType(type)
        return self.getDataByDate(dateRange)
    
    def exportReport(self, report):
        self.repo.insertReport(report)

    def getReportData(self, reportID):
        return self.repo.getByID(reportID)
    
    def getAllReportData(self):
        return self.repo.getAll()
    
    def getDataByDate(self, dateRange: tuple):
        return self.repoTransaction.getByDateRange(dateRange[0], dateRange[1])

    def getDateRangeByType(self, type):
        if "day" in type:
            parts = type.split(",")
            if len(parts) == 1:
                return self.getTodayDateRange()
            else:
                return self.getXDayAgoDateRange(int(parts[1]))
        elif "week" in type:
            parts = type.split(",")
            if len(parts) == 1:
                return self.getThisWeekDateRange()
            else:
                return self.getXWeekAgoDateRange(int(parts[1]))
        elif "month" in type:
            parts = type.split(",")
            if len(parts) == 1:
                return self.getThisMonthDateRange()
            else:
                return self.getXMonthAgoDateRange(int(parts[1]))
        elif "years" in type:
            parts = type.split(",")
            if len(parts) == 1:
                return self.getThisYearDateRange()
            else:
                return self.getXYearAgoDateRange(int(parts[1]))
        else:
            return None
        
    def getTodayDateRange(self):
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
        return (start, end)

    def getXDayAgoDateRange(self, x: int):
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
        return (start, end)

    def getThisWeekDateRange(self):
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
        return (start, end)

    def getXWeekAgoDateRange(self, x: int):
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
        return (start, end)

    def getThisMonthDateRange(self):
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
        return (start, end)

    def getXMonthAgoDateRange(self, x: int):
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
        return (start, end)

    def getThisYearDateRange(self):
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
        return (start, end)

    def getXYearAgoDateRange(self, x: int):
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
        return (start, end)
    
    def getDataForEachCategory(self, data: list):
        categories = [] #(qty, cat)
        for row in data:
            for item in row["items"]:
                found = False
                catIndex = 0
                for cat in categories:
                    if cat["cat"] == item["cat"]:
                        found = True
                        break
                    catIndex += 1
                if found == False:
                    category = {
                        "qty": item["qty"],
                        "cat": item["cat"]
                    }
                    categories.append(category)
                else:
                    categories[catIndex]["qty"] += item["qty"]
        return categories

    def getDataForEachProduct(self, data: list):
        items = [] #(qty, name)
        for row in data:
            for item1 in row["items"]:
                found = False
                itemIndex = 0
                for item in items:
                    if item["name"] == item1["name"]:
                        found = True
                        break
                    itemIndex += 1
                if found == False:
                    itemData = {
                        "qty": item1["qty"],
                        "name": item1["name"]
                    }
                    items.append(itemData)
                else:
                    items[itemIndex]["qty"] += item1["qty"]
        return items

    def getDataForEachDay(self, data: list, dateRange: tuple):
        todays = [] # (date, count, revenue)
        dayCount = (dateRange[1] - dateRange[0]).days + 1
        for i in range(dayCount):
            day = {
                "date": (dateRange[0] + timedelta(days=i)),
                "qty": 0,
                "revenue": 0
            }
            todays.append(day)
        for row in data:
            i = (row["date"] - dateRange[0]).days
            itemCount = 0
            for item in row["items"]:
                itemCount += item["qty"]
            todays[i]["qty"] += itemCount
            todays[i]["revenue"] += row["totalPayment"]
        return todays

    def loadProductData(self):
        return self.repoProduct.getAllProducts()
    
    def convertData(self, data): # data = #[(productlist, totalpayment, date, memberID)]
        newDatas = [] # (listproductNew[], totalpayment, date, memberID)
        products = self.loadProductData()
        for transaction in data:
            isFirst = True
            items = [] # (id, qty, name, cat)
            prev = transaction[0]
            i = 0
            for item in transaction[0]:
                if prev == item and isFirst == False:
                    items[i]["qty"] += 1
                else:
                    name = None
                    category = None
                    for product in products:
                        if product.productID == item:
                            name = product.name
                            category = product.category
                            break
                        
                    if (not name) and (not category):
                        name = f"Unknown Product ({item})"
                        category = "Uncategorized"
                    
                    newItem = {
                        "id": item,
                        "qty": 1,
                        "name": name,
                        "cat": category
                    }
                    items.append(newItem)
                    i += 1
                    prev = item
                    if isFirst:
                        isFirst = False
                        i = 0
            currentMemberID = transaction[3] if len(transaction) > 3 else None

            newData = {
                "items": items,
                "totalPayment": transaction[1],
                "date": transaction[2],
                "memberID": currentMemberID
            }
            newDatas.append(newData)
        return newDatas

    def summarizeReport(self, type):
        rawData = self.generateReport(type) #[(productlist, totalpayment, date)]
        data = self.convertData(rawData)
        categories = self.getDataForEachCategory(data)
        products = self.getDataForEachProduct(data)
        days = self.getDataForEachDay(data, self.getDateRangeByType(type))
        for category in categories:
            print(category)
        for product in products:
            print(product)
        for day in days:
            print(day)
    
    def getTopSpenders(self, data: list, limit: int = 10):
        """
        Mengelompokkan transaksi berdasarkan Member, menjumlahkan total belanja,
        dan mengembalikan Top N member.
        """
        member_stats = {} 

        # 1. Agregasi / Grouping
        for t in data:
            mid = t.get("memberID")
            if mid and mid != 0:
                if mid not in member_stats:
                    member_stats[mid] = 0
                member_stats[mid] += t["totalPayment"]
        
        # 2. Sorting (Terbesar ke Terkecil)
        sorted_members = sorted(
            member_stats.items(), 
            key=lambda item: item[1], 
            reverse=True
        )[:limit]
        
        # 3. Formatting untuk View
        result = []
        for mid, total in sorted_members:
            # Mengambil nama member, pastikan repoMember tersedia
            member = self.repoMember.getMemberByID(mid)
            name = member.name if member else f"Unknown ({mid})"
            
            result.append({
                "name": name, 
                "total": total,
                "label": "Total Spend"
            })
            
        return result

    # --- FITUR BARU: TOTAL MEMBERS ---
    def getTotalMembers(self):
        """
        Mengembalikan total jumlah member yang terdaftar di database.
        """
        members = self.repoMember.getAllMembers()
        return len(members)