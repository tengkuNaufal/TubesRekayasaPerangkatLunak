import os
import sys
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, 
    QPushButton, QFrame, QGridLayout, QScrollArea, QSizePolicy,
    QGraphicsDropShadowEffect, QMessageBox, QInputDialog
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QIcon, QColor, QFont, QCursor
import os

# Matplotlib untuk Grafik
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

from src.controller.ReportController import ReportController

# --- KONSTANTA WARNA ---
COLOR_BG = "#fcf8f5" 
COLOR_WHITE = "#FFFFFF"
COLOR_PRIMARY = "#0f5132" 
COLOR_PRIMARY_HOVER = "#0a3622"
COLOR_ACCENT = "#F2CA1E"
COLOR_TEXT_DARK = "#2B3674"
COLOR_TEXT_GRAY = "#A3AED0"
COLOR_GREEN_TEXT = "#05CD99"

def apply_shadow(widget, blur=20, x=0, y=5, alpha=15):
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(blur)
    shadow.setXOffset(x)
    shadow.setYOffset(y)
    shadow.setColor(QColor(0, 0, 0, alpha))
    widget.setGraphicsEffect(shadow)

class KPICard(QFrame):
    def __init__(self, icon_char, title, value, percentage, bg_icon_color="#E6F7FF", text_icon_color="#006C3F"):
        super().__init__()
        self.setStyleSheet(f"KPICard {{ background-color: {COLOR_WHITE}; border-radius: 10px; border: 1px solid #e0e0e0; }}")
        self.setFixedHeight(150) 
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        header_layout = QHBoxLayout()
        icon_lbl = QLabel(icon_char)
        icon_lbl.setFixedSize(40, 40)
        icon_lbl.setAlignment(Qt.AlignCenter)
        icon_lbl.setStyleSheet(f"background-color: {bg_icon_color}; color: {text_icon_color}; border-radius: 20px; font-size: 18px; font-weight: bold;")
        
        self.perc_lbl = QLabel(f" {percentage}")
        self.perc_lbl.setStyleSheet(f"color: {COLOR_GREEN_TEXT}; font-weight: bold; font-size: 12px;")
        
        header_layout.addWidget(icon_lbl)
        header_layout.addStretch()
        header_layout.addWidget(self.perc_lbl)
        
        title_lbl = QLabel(title)
        title_lbl.setStyleSheet(f"color: {COLOR_TEXT_GRAY}; font-size: 13px;")
        
        self.value_lbl = QLabel(value)
        self.value_lbl.setStyleSheet(f"color: {COLOR_PRIMARY}; font-size: 22px; font-weight: bold;")
        
        self.unit_lbl = QLabel("")
        self.unit_lbl.setStyleSheet(f"color: {COLOR_TEXT_GRAY}; font-size: 12px;")
        
        layout.addLayout(header_layout)
        layout.addSpacing(10)
        layout.addWidget(title_lbl)
        layout.addWidget(self.value_lbl)
        layout.addWidget(self.unit_lbl) 

class ChartWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"background-color: {COLOR_WHITE}; border-radius: 10px; border: 1px solid #e0e0e0;")
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(15, 15, 15, 15)

class ReportView(QWidget):
    def __init__(self):
        super().__init__()
        self.controller = ReportController()
        self.initUI()
        self.refreshData("week") 

    def initUI(self):
        self.setWindowTitle("Reports & Analytics")
        self.setStyleSheet(f"background-color: {COLOR_BG}; font-family: 'Segoe UI', sans-serif;")
        self.resize(1366, 800)

        # Main Layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0) # Zero margins for full header
        main_layout.setSpacing(0)

        # --- 1. NAVIGATION HEADER ---
        navFrame = QFrame()
        navFrame.setFixedHeight(70)
        navFrame.setStyleSheet("QFrame { background-color: white; border-bottom: 1px solid #e0e0e0; }")
        
        navLayout = QHBoxLayout(navFrame)
        navLayout.setContentsMargins(30, 0, 30, 0)
        navLayout.setSpacing(20)

        # Tombol Back
        self.btnBack = QPushButton("←  Back to Dashboard")
        self.btnBack.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnBack.setStyleSheet(f"""
            QPushButton {{ 
                color: {COLOR_PRIMARY}; 
                font-weight: bold; 
                font-size: 14px; 
                border: none; 
                background: transparent; 
                text-align: left; 
            }}
            QPushButton:hover {{ color: {COLOR_PRIMARY_HOVER}; text-decoration: underline; }}
        """)
        self.btnBack.clicked.connect(self.close)

        separator = QFrame()
        separator.setFixedSize(1, 25)
        separator.setStyleSheet("background-color: #e0e0e0;")

        navLayout.addWidget(self.btnBack)
        navLayout.addWidget(separator)
        navLayout.addStretch()
        main_layout.addWidget(navFrame)

        # --- 2. CONTENT CONTAINER (Scrollable) ---
        contentWidget = QWidget()
        contentLayout = QVBoxLayout(contentWidget)
        contentLayout.setContentsMargins(30, 30, 30, 30)
        contentLayout.setSpacing(20)

        # --- PAGE HEADER WITH FILTERS & EXPORT BUTTON ---
        header_layout = QHBoxLayout()
        text_layout = QVBoxLayout()
        title = QLabel("Reports & Analytics")
        title.setStyleSheet(f"color: {COLOR_PRIMARY}; font-size: 24px; font-weight: bold;")
        sub = QLabel("Business performance insights")
        sub.setStyleSheet("color: #666; font-size: 14px;")
        text_layout.addWidget(title); text_layout.addWidget(sub)
        
        # Filter Dropdown
        self.filter_date = QComboBox()
        self.filter_date.addItems(["This Week", "This Month", "This Year"])
        self.filter_date.currentTextChanged.connect(self.onFilterChange)
        self.filter_date.setCursor(Qt.PointingHandCursor)
        self.filter_date.setStyleSheet(f"""
            QComboBox {{
                background-color: {COLOR_WHITE};
                color: #333;
                border-radius: 5px;
                padding: 8px 15px;
                min-width: 120px;
                border: 1px solid #ccc;
                font-weight: 600;
            }}
            QComboBox::drop-down {{ border: 0px; }}
        """)

        # --- EXPORT BUTTON (NEW) ---
        self.btnExport = QPushButton("📄 Export Report")
        self.btnExport.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnExport.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLOR_PRIMARY};
                color: white;
                border: none;
                padding: 8px 15px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 13px;
            }}
            QPushButton:hover {{ background-color: {COLOR_PRIMARY_HOVER}; }}
        """)
        self.btnExport.clicked.connect(self.handleExport)

        header_layout.addLayout(text_layout)
        header_layout.addStretch()
        header_layout.addWidget(self.filter_date)
        header_layout.addSpacing(10) # Jarak antara dropdown dan tombol
        header_layout.addWidget(self.btnExport)
        
        contentLayout.addLayout(header_layout)

        # --- GRID DASHBOARD ---
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: transparent;")
        
        grid_container = QWidget()
        self.grid_layout = QGridLayout(grid_container)
        self.grid_layout.setSpacing(20)
        self.grid_layout.setContentsMargins(5, 5, 5, 5)
        
        self.grid_layout.setColumnStretch(0, 1)
        self.grid_layout.setColumnStretch(1, 1)
        self.grid_layout.setColumnStretch(2, 1)
        self.grid_layout.setColumnStretch(3, 1)

        # ROW 1: KPI CARDS
        self.card_revenue = KPICard("$", "Total Revenue", "Rp 0", "", bg_icon_color="#E9FBF3", text_icon_color="#05CD99")
        self.card_trans = KPICard("🧾", "Total Transactions", "0", "", bg_icon_color="#F4F7FE", text_icon_color="#4318FF")
        self.card_top = KPICard("🏆", "Top-Selling Product", "-", "0 units", bg_icon_color="#FFF9E0", text_icon_color="#FFB547")
        self.card_member = KPICard("👥", "Total Members", "0", "", bg_icon_color="#F3EFFF", text_icon_color="#A16EFF")

        self.grid_layout.addWidget(self.card_revenue, 0, 0)
        self.grid_layout.addWidget(self.card_trans, 0, 1)
        self.grid_layout.addWidget(self.card_top, 0, 2)
        self.grid_layout.addWidget(self.card_member, 0, 3) 

        # ROW 2: CHARTS & LISTS
        # Sales Trend (Span 2)
        self.chart_trend_frame = ChartWidget()
        self.createSalesTrendChart()
        self.grid_layout.addWidget(self.chart_trend_frame, 1, 0, 1, 2) 
        
        # Product Performance (Span 1)
        self.chart_prod_frame = ChartWidget()
        self.createProductPerfChart()
        self.grid_layout.addWidget(self.chart_prod_frame, 1, 2, 1, 1)

        # Side Panel (Span 1)
        side_panel = QWidget()
        side_layout = QVBoxLayout(side_panel)
        side_layout.setContentsMargins(0, 0, 0, 0)
        side_layout.setSpacing(20)
        
        def createListFrame(title_text):
            frame = QFrame()
            frame.setStyleSheet(f"background-color: {COLOR_WHITE}; border-radius: 10px; border: 1px solid #e0e0e0;")
            l = QVBoxLayout(frame)
            t = QLabel(title_text)
            t.setStyleSheet(f"color: {COLOR_PRIMARY}; font-weight: bold; font-size: 16px;")
            l.addWidget(t)
            
            ic = QWidget()
            il = QVBoxLayout(ic); il.setContentsMargins(0, 10, 0, 0); il.setAlignment(Qt.AlignTop); il.setSpacing(10)
            s = QScrollArea(); s.setWidget(ic); s.setWidgetResizable(True); s.setStyleSheet("border: none;")
            l.addWidget(s)
            return frame

        self.high_val_frame = createListFrame("Top 10 Spenders")
        self.best_seller_frame = createListFrame("Best Sellers")

        side_layout.addWidget(self.high_val_frame)
        side_layout.addWidget(self.best_seller_frame)
        
        self.grid_layout.addWidget(side_panel, 1, 3, 1, 1) 

        scroll.setWidget(grid_container)
        contentLayout.addWidget(scroll)
        main_layout.addWidget(contentWidget)

    def createSalesTrendChart(self):
        self.fig_trend = Figure(figsize=(5, 4), dpi=100, facecolor=COLOR_WHITE)
        self.ax_trend = self.fig_trend.add_subplot(111)
        self.canvas_trend = FigureCanvas(self.fig_trend)
        self.canvas_trend.setStyleSheet("background-color: transparent;")
        
        layout = self.chart_trend_frame.layout
        title = QLabel("Sales Trend")
        title.setStyleSheet(f"color: {COLOR_PRIMARY}; font-weight: bold; font-size: 16px;")
        layout.addWidget(title)
        layout.addWidget(self.canvas_trend)

    def createProductPerfChart(self):
        self.fig_prod = Figure(figsize=(4, 4), dpi=100, facecolor=COLOR_WHITE)
        self.ax_prod = self.fig_prod.add_subplot(111)
        self.canvas_prod = FigureCanvas(self.fig_prod)
        
        layout = self.chart_prod_frame.layout
        title = QLabel("Product Performance")
        title.setStyleSheet(f"color: {COLOR_PRIMARY}; font-weight: bold; font-size: 16px;")
        layout.addWidget(title)
        layout.addWidget(self.canvas_prod)

    def onFilterChange(self, text):
        if "Week" in text: self.refreshData("week")
        elif "Month" in text: self.refreshData("month")
        elif "Year" in text: self.refreshData("years")


    def refreshData(self, period_type="week"):
        try:
            raw_data = self.controller.generateReport(period_type) 
            if raw_data is None: raw_data = []
            
            processed_data = self.controller.convertData(raw_data)
            if processed_data is None: processed_data = []

            raw_categories = self.controller.getDataForEachCategory(processed_data)
            categories_data = [c for c in raw_categories if c['cat'] != "Uncategorized"]
            products_data = self.controller.getDataForEachProduct(processed_data)
            
            date_range = self.controller.getDateRangeByType(period_type)
            days_data = self.controller.getDataForEachDay(processed_data, date_range)
            
            total_rev = sum([d['revenue'] for d in days_data])
            total_trans = len(processed_data)
            
            valid_products = [p for p in products_data if "Unknown Product" not in p['name']]
            top_product_name = "-"
            top_product_qty = 0
            if valid_products:
                sorted_prods = sorted(valid_products, key=lambda x: x['qty'], reverse=True)
                top_product_name = sorted_prods[0]['name']
                top_product_qty = sorted_prods[0]['qty']

            self.card_revenue.value_lbl.setText(f"Rp {total_rev:,.0f}".replace(",", "."))
            self.card_trans.value_lbl.setText(f"{total_trans}")
            self.card_top.value_lbl.setText(f"{top_product_name}")
            self.card_top.perc_lbl.setText(f"{top_product_qty} units sold")

            total_members = self.controller.getTotalMembers()
            self.card_member.value_lbl.setText(f"{total_members}")
            self.card_member.perc_lbl.setText("")

            self.ax_trend.clear()
            dates = [d['date'] for d in days_data]
            revenues = [d['revenue'] for d in days_data]
            self.ax_trend.plot(dates, revenues, color=COLOR_PRIMARY, linewidth=2.5)
            self.ax_trend.fill_between(dates, revenues, color=COLOR_PRIMARY, alpha=0.08)
            self.ax_trend.spines['top'].set_visible(False)
            self.ax_trend.spines['right'].set_visible(False)
            self.ax_trend.spines['left'].set_visible(False)
            self.ax_trend.spines['bottom'].set_color('#E0E0E0')
            self.ax_trend.grid(axis='y', linestyle='--', alpha=0.5, color='#CCCCCC')
            self.ax_trend.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m'))
            self.ax_trend.tick_params(axis='x', rotation=0, colors='#888', length=0)
            self.ax_trend.tick_params(axis='y', colors='#888', length=0)
            self.canvas_trend.draw()

            self.ax_prod.clear()
            cat_names = [c['cat'] for c in categories_data]
            cat_qtys = [c['qty'] for c in categories_data]
            self.ax_prod.bar(cat_names, cat_qtys, color=COLOR_ACCENT, width=0.6)
            self.ax_prod.spines['top'].set_visible(False)
            self.ax_prod.spines['right'].set_visible(False)
            self.ax_prod.spines['left'].set_visible(False)
            self.ax_prod.spines['bottom'].set_color('#E0E0E0')
            self.ax_prod.grid(axis='y', linestyle='--', alpha=0.5, color='#CCCCCC')
            self.ax_prod.tick_params(axis='x', colors='#888', labelsize=8, length=0, rotation=15)
            self.ax_prod.tick_params(axis='y', colors='#888', labelsize=9, length=0)
            self.canvas_prod.draw()

            self.updateBestSellerList(products_data)
            top_spenders = self.controller.getTopSpenders(processed_data, limit=10)
            self.updateTopSpendersList(top_spenders)

        except Exception as e:
            print(f"Error refreshing data: {e}")

    def updateBestSellerList(self, products_data):
        container = self.best_seller_frame.findChild(QScrollArea).widget()
        layout = container.layout()
        for i in reversed(range(layout.count())): layout.itemAt(i).widget().setParent(None)

        valid_products = [p for p in products_data if "Unknown Product" not in p['name']]
        sorted_prods = sorted(valid_products, key=lambda x: x['qty'], reverse=True)[:5]

        for idx, prod in enumerate(sorted_prods):
            item_widget = QWidget()
            h_layout = QHBoxLayout(item_widget)
            h_layout.setContentsMargins(0, 5, 0, 5)
            
            rank = QLabel(str(idx + 1))
            rank.setFixedSize(24, 24)
            rank.setAlignment(Qt.AlignCenter)
            rank.setStyleSheet(f"background-color: {COLOR_PRIMARY}; color: white; border-radius: 12px; font-weight: bold; font-size: 11px;")
            
            info_layout = QVBoxLayout()
            name_lbl = QLabel(prod['name'])
            name_lbl.setStyleSheet("font-weight: bold; color: #333; font-size: 13px;")
            unit_lbl = QLabel(f"{prod['qty']} units")
            unit_lbl.setStyleSheet("color: #888; font-size: 11px;")
            info_layout.addWidget(name_lbl)
            info_layout.addWidget(unit_lbl)
            
            h_layout.addWidget(rank); h_layout.addSpacing(10); h_layout.addLayout(info_layout); h_layout.addStretch()
            layout.addWidget(item_widget)

    def updateTopSpendersList(self, data):
        container = self.high_val_frame.findChild(QScrollArea).widget()
        layout = container.layout()
        for i in reversed(range(layout.count())): layout.itemAt(i).widget().setParent(None)

        if not data:
            layout.addWidget(QLabel("No data"))
            return

        medal_colors = ["#FFD700", "#C0C0C0", "#CD7F32"] 

        for idx, item in enumerate(data):
            color_rank = medal_colors[idx] if idx < 3 else "#eee"
            text_color = "white" if idx < 3 else "#333"

            item_widget = QWidget()
            item_widget.setStyleSheet(f"background-color: #fafafa; border-radius: 5px; border: 1px solid #eee; margin-bottom: 2px;")
            
            row_layout = QHBoxLayout(item_widget)
            row_layout.setContentsMargins(10, 8, 10, 8)
            
            lbl_rank = QLabel(str(idx + 1))
            lbl_rank.setFixedSize(24, 24)
            lbl_rank.setAlignment(Qt.AlignCenter)
            lbl_rank.setStyleSheet(f"background-color: {color_rank}; color: {text_color}; border-radius: 12px; font-weight: bold; font-size: 11px;")
            
            info_layout = QVBoxLayout()
            lbl_name = QLabel(item['name'])
            lbl_name.setStyleSheet("font-weight: bold; color: #333; font-size: 13px; border: none;")
            info_layout.addWidget(lbl_name)
            
            lbl_total = QLabel(f"Rp {item['total']:,.0f}".replace(",", "."))
            lbl_total.setStyleSheet(f"color: {COLOR_PRIMARY}; font-weight: bold; font-size: 12px; border: none;")
            
            row_layout.addWidget(lbl_rank)
            row_layout.addSpacing(10)
            row_layout.addLayout(info_layout)
            row_layout.addStretch()
            row_layout.addWidget(lbl_total)
            
            layout.addWidget(item_widget)

    
    def handleExport(self):
        # 1. Dialog Pilihan yang Lebih Spesifik
        options = [
            "Weekly Report (PDF)", 
            "Monthly Report (PDF)", 
            "Yearly Report (PDF)", 
            "All Reports Combined (PDF)",
            "Excel Export (All)"
        ]
        
        item, ok = QInputDialog.getItem(self, "Export Report", 
                                        "Select report type:", options, 0, False)
        
        if not ok:
            return

        try:
            # 2. Tentukan Konfigurasi berdasarkan Pilihan
            folder_path = "exports"
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)

            export_func = None
            kwargs = {} # Argument tambahan untuk fungsi controller
            
            if "Weekly" in item:
                base_name = "Weekly_Report"
                extension = ".pdf"
                export_func = self.controller.exportToPDF
                kwargs = {"report_scope": "week"}
                
            elif "Monthly" in item:
                base_name = "Monthly_Report"
                extension = ".pdf"
                export_func = self.controller.exportToPDF
                kwargs = {"report_scope": "month"}
                
            elif "Yearly" in item:
                base_name = "Yearly_Report"
                extension = ".pdf"
                export_func = self.controller.exportToPDF
                kwargs = {"report_scope": "year"}
                
            elif "Combined" in item:
                base_name = "Complete_Report"
                extension = ".pdf"
                export_func = self.controller.exportToPDF
                kwargs = {"report_scope": "all"}
                
            else: # Excel
                base_name = "Transaction_Data"
                extension = ".xlsx"
                export_func = self.controller.exportToExcel
                # Excel function di controller Anda saat ini tidak butuh parameter scope
                # karena dia memang mengexport 3 sheet sekaligus.

            # 3. Loop Nama Unik
            i = 1
            final_filename = ""
            while True:
                temp_filename = f"{base_name}_{i}{extension}"
                if not os.path.exists(os.path.join(folder_path, temp_filename)):
                    final_filename = temp_filename
                    break 
                i += 1

            # 4. Eksekusi
            # Unpack kwargs using **
            path = export_func(filename=final_filename, **kwargs)
            
            if path:
                abs_path = os.path.abspath(path)
                QMessageBox.information(self, "Success", f"Report exported successfully!\n\nSaved to:\n{abs_path}")

        except Exception as e:
            print(f"Error exporting report: {e}")
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "Error", f"Failed to export report.\n{str(e)}")
        