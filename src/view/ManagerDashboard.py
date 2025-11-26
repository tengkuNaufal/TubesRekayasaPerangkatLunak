from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QGridLayout, QFrame, QGraphicsDropShadowEffect, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QCursor, QPixmap
from datetime import datetime
from src.view.FormEmployee import FormEmployee
from src.view.PromoView import PromoView
from src.controller.ProductController import ProductController
from src.controller.EmployeeController import EmployeeController 
from src.controller.InventoryController import InventoryController
from ..controller.MemberController import MemberController
from src.controller.PromoController import PromoController
from src.model.ProductModel import ProductRepository
from src.model.TransactionModel import TransactionRepository
from src.model.PromoModel import PromoRepository
from src.view.ReportView import ReportView

class DashboardCard(QFrame):
    def __init__(self, title, subtitle, iconText, callback=None):
        super().__init__()
        self.setCursor(QCursor(Qt.PointingHandCursor))
        self.callback = callback
        self.setStyleSheet("""
            QFrame { background-color: white; border-radius: 15px; border: 1px solid #e0e0e0; }
            QFrame:hover { border: 1px solid #0f5132; background-color: #f9fdfa; }
        """)
        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        icon = QLabel(iconText)
        icon.setStyleSheet("font-size: 32px; background: transparent; border: none;")
        lblTitle = QLabel(title)
        lblTitle.setStyleSheet("font-size: 16px; font-weight: bold; color: #333; border: none; margin-top: 15px;")
        lblSub = QLabel(subtitle)
        lblSub.setWordWrap(True)
        lblSub.setStyleSheet("font-size: 12px; color: #666; border: none;")
        layout.addWidget(icon)
        layout.addWidget(lblTitle)
        layout.addWidget(lblSub)
        layout.addStretch()
        self.setLayout(layout)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15); shadow.setXOffset(0); shadow.setYOffset(4); shadow.setColor(Qt.gray)
        self.setGraphicsEffect(shadow)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton and self.callback: self.callback()

class StatCard(QFrame):
    def __init__(self, label, value):
        super().__init__()
        self.setStyleSheet("QFrame { background-color: white; border-radius: 10px; border-left: 5px solid #0f5132; }")
        layout = QVBoxLayout()
        lblTitle = QLabel(label)
        lblTitle.setStyleSheet("font-size: 11px; color: #666; border: none;")
        self.lblVal = QLabel(value)
        self.lblVal.setStyleSheet("font-size: 20px; font-weight: bold; color: #0f5132; border: none;")
        layout.addWidget(lblTitle)
        layout.addWidget(self.lblVal)
        self.setLayout(layout)
    
    def updateValue(self, newValue):
        self.lblVal.setText(str(newValue))

class ManagerDashboard(QMainWindow):
    def __init__(self, user, logoutCallback):
        super().__init__()
        self.user = user
        self.logoutCallback = logoutCallback
        self.empController = EmployeeController()
        self.invController = None 
        self.memController = None
        self.prodRepo = ProductRepository()
        self.transRepo = TransactionRepository()
        self.promoRepo = PromoRepository()
        self.setWindowTitle("Cashync Manager Panel")
        self.resize(1200, 800) 
        self.setStyleSheet("background-color: #fcf8f5;") 
        self.initUI()
        self.refreshStats()

    def openPromoManager(self):
        self.promoWindow = PromoView()
        self.promoCtrl = PromoController(self.promoWindow)
        self.promoWindow.closeEvent = lambda event: self.refreshStats() 
        self.promoWindow.show()
    
    def openInventoryManager(self):
        self.invController = InventoryController()
        self.invView = self.invController.get_view()
        originalClose = self.invView.closeEvent
        def newClose(event):
            originalClose(event) if originalClose else None
            self.refreshStats()
            event.accept()
        self.invView.closeEvent = newClose
        self.invView.show()

    def openReportManager(self):
        self.reportWindow = ReportView()
        self.reportWindow.show()

    def initUI(self):
        centralWidget = QWidget()
        mainLayout = QVBoxLayout()
        mainLayout.setContentsMargins(40, 30, 40, 30)
        mainLayout.setSpacing(20)

        # HEADER
        headerLayout = QHBoxLayout()
        IMAGE_PATH = "src/assets/logo.png"
        logoLabel = QLabel() 
        logo_pixmap = QPixmap(IMAGE_PATH)
        scaled_pixmap = logo_pixmap.scaledToWidth(120, Qt.SmoothTransformation) 
        logoLabel.setPixmap(scaled_pixmap)
        logoLabel.setAlignment(Qt.AlignCenter) 
        titleText = QLabel("Cashync Manager Panel"); titleText.setStyleSheet("font-size: 16px; color: #0f5132; margin-left: 10px;")
        
        userBadge = QLabel(f"Hello, {self.user.username}!")
        userBadge.setStyleSheet("font-weight: bold; color: #333;")
        
        roleBadge = QLabel("Manager")
        roleBadge.setStyleSheet("background-color: #fbbf24; color: #78350f; padding: 4px 10px; border-radius: 12px; font-weight: bold; font-size: 11px;")
        btnLogout = QPushButton("Logout"); btnLogout.setCursor(QCursor(Qt.PointingHandCursor))
        btnLogout.setStyleSheet("QPushButton { background: transparent; color: #cc0000; font-weight: bold; border: none; font-size: 12px; } QPushButton:hover { text-decoration: underline; }")
        btnLogout.clicked.connect(self.handleLogout)

        headerLayout.addWidget(logoLabel); headerLayout.addWidget(titleText); headerLayout.addStretch()
        headerLayout.addWidget(userBadge); headerLayout.addSpacing(10); headerLayout.addWidget(roleBadge); headerLayout.addSpacing(20); headerLayout.addWidget(btnLogout)

        # DASHBOARD CONTENT
        dashboardTitle = QLabel("Manager Dashboard"); dashboardTitle.setStyleSheet("font-size: 28px; font-weight: bold; color: #0f5132; margin-top: 10px;")
        dashboardSub = QLabel("Select a feature to manage your business operations"); dashboardSub.setStyleSheet("font-size: 14px; color: #666; margin-bottom: 10px;")

        gridLayout = QGridLayout(); gridLayout.setSpacing(25) 
        self.cardEmp = DashboardCard("Employee Management", "Manage staff data and roles", "👥", self.openEmployeeManager)
        self.cardProd = DashboardCard("Product & Price Control", "View/edit product details and pricing", "🏷️", self.openProductManager)
        self.cardInv = DashboardCard("Inventory Management", "Manage stock, restock levels", "📦", self.openInventoryManager)
        self.cardPromo = DashboardCard("Promotion Management", "Create/edit discount promos", "🎁", self.openPromoManager)
        self.cardReport = DashboardCard("Reports & Analytics", "Access sales and profit insights", "📊", self.openReportManager)
        self.cardSetting = DashboardCard("Member Management", "Manage member data", "🪪", self.openMemberManager)

        gridLayout.addWidget(self.cardEmp, 0, 0); gridLayout.addWidget(self.cardProd, 0, 1); gridLayout.addWidget(self.cardInv, 0, 2)
        gridLayout.addWidget(self.cardPromo, 1, 0); gridLayout.addWidget(self.cardReport, 1, 1); gridLayout.addWidget(self.cardSetting, 1, 2)

        # STATS
        statsLayout = QHBoxLayout(); statsLayout.setSpacing(20)
        self.statEmployeeCard = StatCard("Total Employees", "0")
        self.statProductCard = StatCard("Active Products", "0")
        self.statSalesCard = StatCard("Today's Sales", "Rp 0")
        self.statPromoCard = StatCard("Active Promos", "0")
        statsLayout.addWidget(self.statEmployeeCard)
        statsLayout.addWidget(self.statProductCard)
        statsLayout.addWidget(self.statSalesCard)
        statsLayout.addWidget(self.statPromoCard)

        mainLayout.addLayout(headerLayout); mainLayout.addSpacing(10); mainLayout.addWidget(dashboardTitle)
        mainLayout.addWidget(dashboardSub); mainLayout.addSpacing(10); mainLayout.addLayout(gridLayout)
        mainLayout.addStretch(); mainLayout.addLayout(statsLayout)

        centralWidget.setLayout(mainLayout); self.setCentralWidget(centralWidget)

    def handleLogout(self):
        self.close(); self.logoutCallback()

    def openEmployeeManager(self):
        self.empWindow = FormEmployee()
        self.empWindow.employeeDataChanged.connect(self.refreshStats)
        self.empWindow.show()

    def openProductManager(self):
        self.prodWindow = ProductController()
        self.prodWindow.run()
    
    def openMemberManager(self):
        self.memController = MemberController()
        self.memController.run()

    def refreshStats(self):
        """Mengambil data real-time dari database dan memperbarui kartu statistik"""
        
        # 1. Total Employees
        try:
            employeeList = self.empController.getEmployeeList()
            self.statEmployeeCard.updateValue(len(employeeList))
        except Exception as e:
            print(f"Error fetching employees: {e}")

        # 2. Active Products
        try:
            products = self.prodRepo.getAllProducts() # Mengambil dari ProductModel
            # Menghitung produk yang ada di database
            self.statProductCard.updateValue(len(products))
        except Exception as e:
            print(f"Error fetching products: {e}")

        # 3. Today's Sales
        try:
            transactions = self.transRepo.getAll() # Mengambil dari TransactionModel
            today = datetime.now().date()
            total_sales = 0
            
            if transactions:
                for t in transactions:
                    # t.date adalah object datetime, kita ambil date()-nya saja untuk perbandingan
                    if t.date.date() == today:
                        total_sales += t.totalPayment
            
            # Format rupiah tanpa desimal
            self.statSalesCard.updateValue(f"Rp {total_sales:,.0f}")
        except Exception as e:
            print(f"Error fetching sales: {e}")

        # 4. Active Promos
        try:
            promos = self.promoRepo.getAllPromos() # Mengambil dari PromoModel
            # Filter promo yang isActive == 1
            active_count = len([p for p in promos if p.isActive])
            self.statPromoCard.updateValue(active_count)
        except Exception as e:
            print(f"Error fetching promos: {e}")

    def showNotImplemented(self):
        QMessageBox.information(self, "Info", "Fitur ini belum diimplementasikan (Hanya Layout).")