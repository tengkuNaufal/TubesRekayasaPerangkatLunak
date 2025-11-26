import os
import sys
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, 
    QPushButton, QFrame, QGridLayout, QScrollArea, QSizePolicy,
    QGraphicsDropShadowEffect,QMessageBox, QInputDialog
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QIcon, QColor, QFont

# Matplotlib untuk Grafik
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Import Controller
from src.controller.ReportController import ReportController

# --- KONSTANTA WARNA ---
COLOR_BG = "#F4F7FE"
COLOR_WHITE = "#FFFFFF"
COLOR_PRIMARY = "#006C3F"     # Hijau
COLOR_ACCENT = "#F2CA1E"      # Kuning
COLOR_TEXT_DARK = "#2B3674"
COLOR_TEXT_GRAY = "#A3AED0"
COLOR_GREEN_TEXT = "#05CD99"

# --- HELPER UNTUK EFEK BAYANGAN (SHADOW) ---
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
        self.setStyleSheet(f"""
            KPICard {{
                background-color: {COLOR_WHITE};
                border-radius: 20px;
            }}
        """)
        self.setFixedHeight(160) 
        apply_shadow(self)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_layout = QHBoxLayout()
        
        icon_lbl = QLabel(icon_char)
        icon_lbl.setFixedSize(45, 45)
        icon_lbl.setAlignment(Qt.AlignCenter)
        icon_lbl.setStyleSheet(f"""
            background-color: {bg_icon_color};
            color: {text_icon_color};
            border-radius: 22px;
            font-size: 20px;
            font-weight: bold;
        """)
        
        self.perc_lbl = QLabel(f" {percentage}")
        self.perc_lbl.setStyleSheet(f"color: {COLOR_GREEN_TEXT}; font-weight: bold; font-size: 12px;")
        
        header_layout.addWidget(icon_lbl)
        header_layout.addStretch()
        header_layout.addWidget(self.perc_lbl)
        
        # Content
        title_lbl = QLabel(title)
        title_lbl.setStyleSheet(f"color: {COLOR_TEXT_GRAY}; font-size: 14px;")
        
        self.value_lbl = QLabel(value)
        self.value_lbl.setStyleSheet(f"color: {COLOR_TEXT_DARK}; font-size: 24px; font-weight: bold;")
        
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
        self.setStyleSheet(f"background-color: {COLOR_WHITE}; border-radius: 20px;")
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(15, 15, 15, 15)
        apply_shadow(self)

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
        main_layout.setContentsMargins(30, 30, 30, 30)

        # --- HEADER ---
        header_layout = QHBoxLayout()
        title = QLabel("Reports & Analytics")
        title.setStyleSheet(f"color: {COLOR_TEXT_DARK}; font-size: 28px; font-weight: 800;")
        
        self.filter_date = QComboBox()
        self.filter_date.addItems(["This Week", "This Month", "This Year"])
        self.filter_date.currentTextChanged.connect(self.onFilterChange)
        self.filter_date.setCursor(Qt.PointingHandCursor)
        
        filter_cashier = QComboBox()
        filter_cashier.addItems(["All Cashiers"])
        
        filter_cat = QComboBox()
        filter_cat.addItems(["All Categories"])
        
        btn_export = QPushButton(" Export Report")
        btn_export.setCursor(Qt.PointingHandCursor)
        btn_export.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLOR_ACCENT};
                color: #4A3E00;
                font-weight: bold;
                border-radius: 10px;
                padding: 8px 20px;
                font-size: 13px;
            }}
            QPushButton:hover {{ background-color: #D4B01A; }}
        """)
        
        combo_style = f"""
            QComboBox {{
                background-color: {COLOR_WHITE};
                color: {COLOR_TEXT_DARK};
                border-radius: 10px;
                padding: 6px 15px;
                min-width: 110px;
                border: none;
                font-weight: 600;
            }}
            QComboBox::drop-down {{ border: 0px; }}
        """
        self.filter_date.setStyleSheet(combo_style)
        filter_cashier.setStyleSheet(combo_style)
        filter_cat.setStyleSheet(combo_style)

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.filter_date)
        header_layout.addWidget(filter_cashier)
        header_layout.addWidget(filter_cat)
        header_layout.addWidget(btn_export)
        
        main_layout.addLayout(header_layout)
        main_layout.addSpacing(25)

        # --- SCROLL AREA ---
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: transparent;")
        
        content_widget = QWidget()
        self.content_layout = QGridLayout(content_widget)
        self.content_layout.setSpacing(25)
        self.content_layout.setContentsMargins(5, 5, 5, 5)
        
        # --- LAYOUT CONFIGURATION (PERUBAHAN DI SINI) ---
        # Kita ubah rasionya menjadi 2:2:2:1 (Sidebar dapat 1 bagian penuh)
        # Atau agar lebih lebar lagi untuk sidebar: 2:2:2:1.5 
        # Kita gunakan integer, jadi: 4:4:4:3 (Sidebar hampir selebar chart)
        
        self.content_layout.setColumnStretch(0, 2) # Chart Kiri
        self.content_layout.setColumnStretch(1, 2) # Chart Tengah
        self.content_layout.setColumnStretch(2, 2) # Chart Kanan
        self.content_layout.setColumnStretch(3, 2) # Sidebar (LEBIH LEBAR SEKARANG)

        # --- ROW 1: KPI CARDS ---
        self.card_revenue = KPICard("$", "Total Revenue", "Rp 0", "↗ 0%", bg_icon_color="#E9FBF3", text_icon_color="#05CD99")
        self.card_trans = KPICard("🧾", "Total Transactions", "0", "↗ 0%", bg_icon_color="#F4F7FE", text_icon_color="#4318FF")
        self.card_top = KPICard("🏆", "Top-Selling Product", "-", "0 units", bg_icon_color="#FFF9E0", text_icon_color="#FFB547")
        self.card_member = KPICard("👥", "New Members", "0", "↗ 0%", bg_icon_color="#F3EFFF", text_icon_color="#A16EFF")

        self.content_layout.addWidget(self.card_revenue, 0, 0)
        self.content_layout.addWidget(self.card_trans, 0, 1)
        self.content_layout.addWidget(self.card_top, 0, 2)
        self.content_layout.addWidget(self.card_member, 0, 3) 

        # --- ROW 2: CHARTS & LISTS ---
        # 1. Sales Trend Chart (Line) -> Span 2 kolom
        self.chart_trend_frame = ChartWidget()
        self.createSalesTrendChart()
        self.content_layout.addWidget(self.chart_trend_frame, 1, 0, 1, 2) 
        
        # 2. Product Performance (Bar) -> Span 1 kolom
        self.chart_prod_frame = ChartWidget()
        self.createProductPerfChart()
        self.content_layout.addWidget(self.chart_prod_frame, 1, 2, 1, 1)

        # 3. Side Panel -> Kolom 3
        side_panel = QWidget()
        side_layout = QVBoxLayout(side_panel)
        side_layout.setContentsMargins(0, 0, 0, 0)
        side_layout.setSpacing(25)

        self.high_val_frame = self.createListFrame("Top 10 Spenders") # Judul Baru
        self.best_seller_frame = self.createListFrame("Best Sellers")

        side_layout.addWidget(self.high_val_frame)
        side_layout.addWidget(self.best_seller_frame)
        
        self.content_layout.addWidget(side_panel, 1, 3, 1, 1) 
        btn_export.clicked.connect(self.handleExport)

        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)

    def createListFrame(self, title_text):
        frame = QFrame()
        frame.setStyleSheet(f"background-color: {COLOR_WHITE}; border-radius: 20px;")
        apply_shadow(frame)
        
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel(title_text)
        title.setStyleSheet(f"color: {COLOR_TEXT_DARK}; font-weight: bold; font-size: 18px;")
        layout.addWidget(title)
        
        item_container = QWidget()
        item_layout = QVBoxLayout(item_container)
        item_layout.setContentsMargins(0, 10, 0, 0)
        item_layout.setAlignment(Qt.AlignTop)
        item_layout.setSpacing(10)
        
        scroll = QScrollArea()
        scroll.setWidget(item_container)
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none;")
        
        layout.addWidget(scroll)
        return frame

    def createSalesTrendChart(self):
        self.fig_trend = Figure(figsize=(5, 4), dpi=100, facecolor=COLOR_WHITE)
        self.ax_trend = self.fig_trend.add_subplot(111)
        self.canvas_trend = FigureCanvas(self.fig_trend)
        self.canvas_trend.setStyleSheet("background-color: transparent;")
        
        layout = self.chart_trend_frame.layout
        title = QLabel("Sales Trend")
        title.setStyleSheet(f"color: {COLOR_TEXT_DARK}; font-weight: bold; font-size: 18px;")
        layout.addWidget(title)
        layout.addWidget(self.canvas_trend)

    def createProductPerfChart(self):
        self.fig_prod = Figure(figsize=(4, 4), dpi=100, facecolor=COLOR_WHITE)
        self.ax_prod = self.fig_prod.add_subplot(111)
        self.canvas_prod = FigureCanvas(self.fig_prod)
        
        layout = self.chart_prod_frame.layout
        title = QLabel("Product Performance")
        title.setStyleSheet(f"color: {COLOR_TEXT_DARK}; font-weight: bold; font-size: 18px;")
        layout.addWidget(title)
        layout.addWidget(self.canvas_prod)

    def onFilterChange(self, text):
        if "Week" in text:
            self.refreshData("week")
        elif "Month" in text:
            self.refreshData("month")
        elif "Year" in text:
            self.refreshData("years")

    def refreshData(self, period_type="week"):
        try:
            raw_data = self.controller.generateReport(period_type) 
            if raw_data is None: raw_data = []
            
            processed_data = self.controller.convertData(raw_data)
            if processed_data is None: processed_data = []

            categories_data = self.controller.getDataForEachCategory(processed_data)
            products_data = self.controller.getDataForEachProduct(processed_data)
            
            date_range = self.controller.getDateRangeByType(period_type)
            days_data = self.controller.getDataForEachDay(processed_data, date_range)
            
            total_rev = sum([d['revenue'] for d in days_data])
            total_qty = sum([d['qty'] for d in days_data])
            total_trans = len(processed_data)
            
            top_product_name = "-"
            top_product_qty = 0
            if products_data:
                sorted_prods = sorted(products_data, key=lambda x: x['qty'], reverse=True)
                top_product_name = sorted_prods[0]['name']
                top_product_qty = sorted_prods[0]['qty']

            self.card_revenue.value_lbl.setText(f"Rp {total_rev:,.0f}".replace(",", "."))
            self.card_trans.value_lbl.setText(f"{total_trans}")
            self.card_top.value_lbl.setText(f"{top_product_name}")
            self.card_top.perc_lbl.setText(f"{top_product_qty} units sold")

            # Charts Update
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
            self.ax_prod.bar(cat_names, cat_qtys, color=COLOR_ACCENT, width=0.6, zorder=3)
            self.ax_prod.spines['top'].set_visible(False)
            self.ax_prod.spines['right'].set_visible(False)
            self.ax_prod.spines['left'].set_visible(False)
            self.ax_prod.spines['bottom'].set_color('#E0E0E0')
            self.ax_prod.grid(axis='y', linestyle='--', alpha=0.5, color='#CCCCCC', zorder=0)
            self.ax_prod.tick_params(axis='x', colors='#888', labelsize=9, length=0)
            self.ax_prod.tick_params(axis='y', colors='#888', labelsize=9, length=0)
            self.canvas_prod.draw()

            # Lists
            self.updateBestSellerList(products_data)
            
            # --- UPDATE TOP SPENDERS LIMIT 10 ---
            top_spenders = self.controller.getTopSpenders(processed_data, limit=10)
            self.updateTopSpendersList(top_spenders)

        except Exception as e:
            print(f"Error refreshing data: {e}")
            import traceback
            traceback.print_exc()

    def updateBestSellerList(self, products_data):
        container = self.best_seller_frame.findChild(QScrollArea).widget()
        layout = container.layout()
        for i in reversed(range(layout.count())): 
            layout.itemAt(i).widget().setParent(None)

        sorted_prods = sorted(products_data, key=lambda x: x['qty'], reverse=True)[:5]

        for idx, prod in enumerate(sorted_prods):
            item_widget = QWidget()
            h_layout = QHBoxLayout(item_widget)
            h_layout.setContentsMargins(0, 5, 0, 5)
            
            rank = QLabel(str(idx + 1))
            rank.setFixedSize(26, 26)
            rank.setAlignment(Qt.AlignCenter)
            rank.setStyleSheet(f"background-color: {COLOR_PRIMARY}; color: white; border-radius: 13px; font-weight: bold; font-size: 11px;")
            
            info_layout = QVBoxLayout()
            name_lbl = QLabel(prod['name'])
            name_lbl.setStyleSheet("font-weight: bold; color: #333; font-size: 13px;")
            unit_lbl = QLabel(f"{prod['qty']} units")
            unit_lbl.setStyleSheet("color: #888; font-size: 11px;")
            info_layout.addWidget(name_lbl)
            info_layout.addWidget(unit_lbl)
            
            trend = QLabel("↗")
            trend.setStyleSheet(f"color: {COLOR_GREEN_TEXT}; font-size: 14px; font-weight: bold;")
            
            h_layout.addWidget(rank)
            h_layout.addSpacing(10)
            h_layout.addLayout(info_layout)
            h_layout.addStretch()
            h_layout.addWidget(trend)
            layout.addWidget(item_widget)

    def updateTopSpendersList(self, data):
        container = self.high_val_frame.findChild(QScrollArea).widget()
        layout = container.layout()
        for i in reversed(range(layout.count())): 
            layout.itemAt(i).widget().setParent(None)

        if not data:
            lbl = QLabel("No member transactions")
            lbl.setStyleSheet("color: #999; padding: 10px; font-style: italic;")
            lbl.setAlignment(Qt.AlignCenter)
            layout.addWidget(lbl)
            return

        # Warna Medali untuk Juara 1, 2, 3
        medal_colors = ["#FFD700", "#C0C0C0", "#CD7F32"] 

        for idx, item in enumerate(data):
            name = item['name']
            total = item['total']
            
            # --- LOGIKA WARNA MEDALI ---
            if idx < 3:
                # Top 3 (Emas, Perak, Perunggu)
                color_border = medal_colors[idx]
                color_rank_bg = medal_colors[idx]
                color_rank_text = "white"
                font_weight = "bold"
            else:
                # Rank 4-10 (Standard)
                color_border = "#E0E0E0" # Abu-abu muda
                color_rank_bg = "#F0F0F0" 
                color_rank_text = "#666"
                font_weight = "normal"

            item_widget = QWidget()
            apply_shadow(item_widget, blur=5, alpha=10, y=2)
            item_widget.setStyleSheet(f"""
                QWidget {{
                    background-color: #FAFAFA; 
                    border-radius: 10px; 
                    border-left: 5px solid {color_border};
                    margin-bottom: 5px;
                }}
            """)
            
            row_layout = QHBoxLayout(item_widget)
            row_layout.setContentsMargins(15, 12, 15, 12)
            
            # Circle Rank
            lbl_rank = QLabel(str(idx + 1))
            lbl_rank.setFixedSize(28, 28)
            lbl_rank.setAlignment(Qt.AlignCenter)
            # Style dinamis berdasarkan rank
            lbl_rank.setStyleSheet(f"""
                background-color: {color_rank_bg}; 
                color: {color_rank_text}; 
                border-radius: 14px; 
                font-weight: {font_weight}; font-size: 11px;
            """)
            
            info_layout = QVBoxLayout()
            lbl_name = QLabel(name)
            lbl_name.setStyleSheet("font-weight: bold; color: #333; border: none; font-size: 13px;")
            lbl_tag = QLabel("Top Spender" if idx < 3 else "Member")
            lbl_tag.setStyleSheet("color: #888; font-size: 10px; border: none;")
            info_layout.addWidget(lbl_name)
            info_layout.addWidget(lbl_tag)
            
            lbl_total = QLabel(f"Rp {total:,.0f}".replace(",", "."))
            lbl_total.setStyleSheet(f"color: {COLOR_PRIMARY}; font-weight: bold; font-size: 13px; border: none;")
            
            row_layout.addWidget(lbl_rank)
            row_layout.addSpacing(12)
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
        