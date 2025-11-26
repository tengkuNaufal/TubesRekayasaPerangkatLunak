from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image as RLImage, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER
from src.model.ReportModel import Report, ReportRepository
from src.model.ProductModel import Product, ProductRepository
from src.model.TransactionModel import TransactionRepository
from src.model.MemberModel import MemberRepository
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.drawing.image import Image
from openpyxl.utils import get_column_letter
from datetime import datetime, timedelta
import pandas as pd
import calendar
import os

from datetime import datetime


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
    
    def getTopSpenders(self, data: list, limit: int = 10):
        """
        Mengelompokkan transaksi berdasarkan Member, menjumlahkan total belanja,
        dan mengembalikan Top N member.
        """
        member_stats = {} 

        for t in data:
            mid = t.get("memberID")
            if mid and mid != 0:
                if mid not in member_stats:
                    member_stats[mid] = 0
                member_stats[mid] += t["totalPayment"]
        
        sorted_members = sorted(
            member_stats.items(), 
            key=lambda item: item[1], 
            reverse=True
        )[:limit]
        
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

    def exportToExcel(self, filename: str):
        try:
            export_dir = "exports"
            if not os.path.exists(export_dir):
                os.makedirs(export_dir)
            filepath = os.path.join(export_dir, filename)

            week_range = self.getThisWeekDateRange()
            data_week = self.repoTransaction.getByDateRange(week_range[0], week_range[1])
            
            month_range = self.getThisMonthDateRange()
            data_month = self.repoTransaction.getByDateRange(month_range[0], month_range[1])
            
            year_range = self.getThisYearDateRange()
            data_year = self.repoTransaction.getByDateRange(year_range[0], year_range[1])

            def create_dataframe(raw_data):
                rows = []
                products = self.loadProductData()
                product_map = {p.productID: p.name for p in products}

                for item in raw_data:
                    product_names = []
                    prod_list = item[0] if isinstance(item[0], list) else []
                    for pid in prod_list:
                        product_names.append(product_map.get(pid, f"ID:{pid}"))
                    
                    product_str = ", ".join(product_names)
                    
                    member_name = "-"
                    if len(item) > 3 and item[3] and item[3] != 0:
                        m = self.repoMember.getMemberByID(item[3])
                        if m: member_name = m.name

                    rows.append({
                        "No": 0, 
                        "Date & Time": item[2].strftime("%d-%m-%Y %H:%M"),
                        "Member Name": member_name,
                        "Items Purchased": product_str,
                        "Total Amount (Rp)": item[1]
                    })
                
                df = pd.DataFrame(rows)
                if not df.empty:
                    df['No'] = range(1, len(df) + 1)
                return df

            df_week = create_dataframe(data_week)
            df_month = create_dataframe(data_month)
            df_year = create_dataframe(data_year)

            logo_path = os.path.join("src", "assets", "logo.png")
            
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                
                self._write_and_style(writer, df_week, "Weekly Report", f"Period: {week_range[0].strftime('%d %b')} - {week_range[1].strftime('%d %b %Y')}", logo_path)
                
                self._write_and_style(writer, df_month, "Monthly Report", f"Period: {month_range[0].strftime('%B %Y')}", logo_path)
                
                self._write_and_style(writer, df_year, "Yearly Report", f"Period: {year_range[0].year}", logo_path)

            print(f"Report exported successfully to: {filepath}")
            return filepath

        except Exception as e:
            print(f"Failed to export excel: {e}")
            import traceback
            traceback.print_exc()
            return None
        

    def _write_and_style(self, writer, df, sheet_name, subtitle, logo_path):
        start_row = 6
        df.to_excel(writer, sheet_name=sheet_name, index=False, startrow=start_row)
        
        workbook = writer.book
        worksheet = writer.sheets[sheet_name]
        
        if os.path.exists(logo_path):
            try:
                img = Image(logo_path)
                img.height = 90
                img.width = 148 
                worksheet.add_image(img, 'A1')
            except Exception as e:
                print(f"Warning: Could not add logo. {e}")

        worksheet['C2'] = "SALES TRANSACTION REPORT"
        worksheet['C2'].font = Font(name='Segoe UI', size=16, bold=True, color="006C3F") # Warna Hijau Brand
        worksheet['C2'].alignment = Alignment(horizontal='left', vertical='center')
        
        worksheet['C3'] = subtitle
        worksheet['C3'].font = Font(name='Segoe UI', size=11, bold=True, color="000000")
        worksheet['C3'].alignment = Alignment(horizontal='left', vertical='center')

        print_date = datetime.now().strftime("%d %B %Y, %H:%M")
        worksheet['E2'] = f"Generated: {print_date}"
        worksheet['E2'].font = Font(size=9, color="888888")
        worksheet['E2'].alignment = Alignment(horizontal='right')

        header_fill = PatternFill(start_color="006C3F", end_color="006C3F", fill_type="solid") # Hijau Brand
        header_font = Font(name='Segoe UI', color="FFFFFF", bold=True)
        thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), 
                             top=Side(style='thin'), bottom=Side(style='thin'))
        center_align = Alignment(horizontal='center', vertical='center')
        left_align = Alignment(horizontal='left', vertical='center')
        
        header_row_idx = start_row + 1
        
        for col_num, column_title in enumerate(df.columns, 1):
            cell = worksheet.cell(row=header_row_idx, column=col_num)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center_align
            cell.border = thin_border
            
            column_letter = get_column_letter(col_num)
            if column_title == "No":
                worksheet.column_dimensions[column_letter].width = 6
            elif column_title == "Date & Time":
                worksheet.column_dimensions[column_letter].width = 20
            elif column_title == "Member Name":
                worksheet.column_dimensions[column_letter].width = 25
            elif column_title == "Items Purchased":
                worksheet.column_dimensions[column_letter].width = 45
            elif column_title == "Total Amount (Rp)":
                worksheet.column_dimensions[column_letter].width = 20

        last_data_row = header_row_idx + len(df)
        for row_num in range(header_row_idx + 1, last_data_row + 1):
            for col_num in range(1, len(df.columns) + 1):
                cell = worksheet.cell(row=row_num, column=col_num)
                cell.border = thin_border
                cell.font = Font(name='Segoe UI', size=10)
                
                col_header = df.columns[col_num - 1]
                if col_header == "No":
                    cell.alignment = center_align
                elif col_header == "Total Amount (Rp)":
                    cell.alignment = Alignment(horizontal='right')
                    cell.number_format = '#,##0'
                else:
                    cell.alignment = left_align
                    cell.alignment = Alignment(wrap_text=True, vertical='center')

        if not df.empty:
            total_row_idx = last_data_row + 1
            total_sum = df['Total Amount (Rp)'].sum()
            
            total_font = Font(name='Segoe UI', size=11, bold=True)
            total_fill = PatternFill(start_color="EEEEEE", end_color="EEEEEE", fill_type="solid")
            
            for col in range(1, 6):
                cell = worksheet.cell(row=total_row_idx, column=col)
                cell.border = thin_border
                cell.fill = total_fill
                cell.font = total_font

                if col == 4:
                    cell.value = "TOTAL TRANSACTION"
                    cell.alignment = Alignment(horizontal='right', vertical='center')
                
                elif col == 5:
                    cell.value = total_sum
                    cell.alignment = Alignment(horizontal='right', vertical='center')
                    cell.number_format = '#,##0'

    def exportToPDF(self, filename="Report_Transaction.pdf", report_scope="all"):
        """
        report_scope options: "week", "month", "year", "all"
        """
        try:
            export_dir = "exports"
            if not os.path.exists(export_dir):
                os.makedirs(export_dir)
            filepath = os.path.join(export_dir, filename)

            doc = SimpleDocTemplate(filepath, pagesize=landscape(A4), 
                                    rightMargin=30, leftMargin=30, 
                                    topMargin=30, bottomMargin=30)
            elements = []
            styles = getSampleStyleSheet()
            
            title_style = ParagraphStyle(name='TitleCustom', parent=styles['Heading1'], 
                                         alignment=TA_CENTER, fontSize=18, 
                                         textColor=colors.black, spaceAfter=5)
            
            subtitle_style = ParagraphStyle(name='SubtitleCustom', parent=styles['Normal'], 
                                            alignment=TA_CENTER, fontSize=12, 
                                            textColor=colors.black, spaceAfter=20)
            
            products = self.loadProductData()
            product_map = {p.productID: p.name for p in products}

            def add_report_section(report_title, period_string, raw_data):
                elements.append(Paragraph(report_title, title_style))
                elements.append(Paragraph(f"Period: {period_string}", subtitle_style))

                table_data = [['No', 'Date & Time', 'Member', 'Items Purchased', 'Total (Rp)']]
                total_sum = 0
                
                if not raw_data:
                    table_data.append(['-', '-', '-', 'No Transactions Found', '0'])
                else:
                    for idx, item in enumerate(raw_data, 1):
                        date_str = item[2].strftime("%d/%m/%Y\n%H:%M")
                        
                        member_name = "-"
                        if len(item) > 3 and item[3] and item[3] != 0:
                            m = self.repoMember.getMemberByID(item[3])
                            if m: member_name = m.name
                        
                        prod_list = item[0] if isinstance(item[0], list) else []
                        product_names = [product_map.get(pid, f"ID:{pid}") for pid in prod_list]
                        product_str = ", ".join(product_names)
                        
                        product_paragraph = Paragraph(product_str, styles["BodyText"])

                        total_rp = f"{item[1]:,.0f}"
                        total_sum += item[1]

                        table_data.append([str(idx), date_str, member_name, product_paragraph, total_rp])

                table_data.append(['', '', '', 'TOTAL TRANSACTION', f"Rp {total_sum:,.0f}"])

                col_widths = [30, 80, 120, 400, 100] 
                t = Table(table_data, colWidths=col_widths)
                t.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#006C3F")),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
                    ('TOPPADDING', (0, 0), (-1, 0), 8),
                    ('BACKGROUND', (0, 1), (-1, -2), colors.white),
                    ('GRID', (0, 0), (-1, -2), 0.5, colors.lightgrey),
                    ('ALIGN', (0, 1), (2, -1), 'LEFT'),
                    ('ALIGN', (-1, 1), (-1, -1), 'RIGHT'),
                    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                    ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor("#EEEEEE")),
                    ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
                    ('ALIGN', (3, -1), (3, -1), 'RIGHT'),
                    ('TEXTCOLOR', (-1, -1), (-1, -1), colors.HexColor("#006C3F")),
                    ('LINEABOVE', (0, -1), (-1, -1), 1, colors.black),
                ]))
                elements.append(t)
                elements.append(PageBreak())

            if report_scope == "week" or report_scope == "all":
                week_range = self.getThisWeekDateRange()
                data_week = self.repoTransaction.getByDateRange(week_range[0], week_range[1])
                str_week = f"{week_range[0].strftime('%d %b')} - {week_range[1].strftime('%d %b %Y')}"
                add_report_section("WEEKLY SALES REPORT", str_week, data_week)

            if report_scope == "month" or report_scope == "all":
                month_range = self.getThisMonthDateRange()
                data_month = self.repoTransaction.getByDateRange(month_range[0], month_range[1])
                str_month = f"{month_range[0].strftime('%B %Y')}"
                add_report_section("MONTHLY SALES REPORT", str_month, data_month)

            if report_scope == "year" or report_scope == "all":
                year_range = self.getThisYearDateRange()
                data_year = self.repoTransaction.getByDateRange(year_range[0], year_range[1])
                str_year = f"{year_range[0].year}"
                add_report_section("YEARLY SALES REPORT", str_year, data_year)

            doc.build(elements)
            print(f"PDF exported successfully: {filepath}")
            return filepath

        except Exception as e:
            print(f"Failed to export PDF: {e}")
            import traceback
            traceback.print_exc()
            return None