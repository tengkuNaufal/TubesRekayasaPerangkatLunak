from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit, 
    QFrame, QAbstractItemView, QDialog, QFormLayout, QSpinBox, 
    QDoubleSpinBox, QMessageBox, QGraphicsDropShadowEffect, QScrollArea, QAbstractSpinBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QFont, QIcon, QCursor

class InventoryView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Inventory Management")
        self.resize(1100, 700)
        self.setStyleSheet("background-color: #fcf8f5; font-family: 'Segoe UI', sans-serif;")

        # --- MAIN LAYOUT (Full Window) ---
        mainLayout = QVBoxLayout()
        mainLayout.setContentsMargins(0, 0, 0, 0)
        mainLayout.setSpacing(0)
        self.setLayout(mainLayout)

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
        self.btnBack.setStyleSheet("""
            QPushButton { 
                color: #0f5132; 
                font-weight: bold; 
                font-size: 14px; 
                border: none; 
                background: transparent; 
                text-align: left; 
            }
            QPushButton:hover { color: #0a3622; text-decoration: underline; }
        """)
        self.btnBack.clicked.connect(self.close)

        # Separator Line
        separator = QFrame()
        separator.setFixedSize(1, 25)
        separator.setStyleSheet("background-color: #e0e0e0;")

        navLayout.addWidget(self.btnBack)
        navLayout.addWidget(separator)
        navLayout.addStretch()
        mainLayout.addWidget(navFrame)

        # --- 2. CONTENT CONTAINER ---
        contentWidget = QWidget()
        contentLayout = QVBoxLayout(contentWidget)
        contentLayout.setContentsMargins(30, 30, 30, 30)
        contentLayout.setSpacing(20)

        # --- HEADER TEXT & SEARCH ---
        headerLayout = QHBoxLayout()
        
        headerTextLayout = QVBoxLayout()
        lblTitle = QLabel("Inventory Management")
        lblTitle.setStyleSheet("font-size: 24px; font-weight: bold; color: #0f5132;")
        lblSub = QLabel("Track stock levels and restock items")
        lblSub.setStyleSheet("font-size: 14px; color: #666; margin-top: 5px;")
        headerTextLayout.addWidget(lblTitle)
        headerTextLayout.addWidget(lblSub)
        
        self.searchBar = QLineEdit()
        self.searchBar.setPlaceholderText("🔍 Search products...")
        self.searchBar.setFixedWidth(300)
        self.searchBar.setStyleSheet("""
            QLineEdit { padding: 10px; border-radius: 5px; border: 1px solid #ccc; background-color: #fafafa; }
            QLineEdit:focus { border: 1px solid #0f5132; background-color: #fff; }
        """)
        self.searchBar.textChanged.connect(self.controller.handle_search)

        headerLayout.addLayout(headerTextLayout)
        headerLayout.addStretch()
        headerLayout.addWidget(self.searchBar)
        contentLayout.addLayout(headerLayout)

        # --- ALERT AREA (Low Stock) ---
        self.alertContainer = QFrame()
        self.alertContainer.setStyleSheet("background-color: #fff3cd; border: 1px solid #ffeeba; border-radius: 5px;")
        self.alertContainer.hide() 
        self.alertLayout = QVBoxLayout(self.alertContainer)
        self.alertLayout.setContentsMargins(15, 15, 15, 15)
        contentLayout.addWidget(self.alertContainer)

        # --- TABLE ---
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Product Name", "Category", "Price", "Stock", "Status", "Actions"])
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("""
            QTableWidget { background-color: white; border-radius: 5px; border: 1px solid #e0e0e0; font-size: 14px; }
            QHeaderView::section { background-color: #0f5132; color: white; padding: 12px; font-weight: bold; border: none; }
            QTableWidget::item { padding-left: 10px; color: #333; border-bottom: 1px solid #f0f0f0; }
            QTableWidget::item:selected { background-color: #eef5f0; color: #0f5132; }
        """)
        contentLayout.addWidget(self.table)
        
        mainLayout.addWidget(contentWidget)

    def display_all_products(self, products):
        self.table.setRowCount(0)
        for row, p in enumerate(products):
            self.table.insertRow(row)
            self.table.setRowHeight(row, 60)

            self.table.setItem(row, 0, QTableWidgetItem(self.controller.get_product_id_string(p.productID)))
            
            nameItem = QTableWidgetItem(p.name)
            nameItem.setFont(QFont("Segoe UI", 10, QFont.Bold))
            self.table.setItem(row, 1, nameItem)
            
            self.table.setItem(row, 2, QTableWidgetItem(p.category))
            self.table.setItem(row, 3, QTableWidgetItem(f"Rp {p.price:,.0f}"))
            
            stockItem = QTableWidgetItem(str(p.stock))
            stockItem.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, 4, stockItem)
            
            status = self.controller.get_product_status(p)
            self.table.setCellWidget(row, 5, self._create_status_badge(status))
            self.table.setCellWidget(row, 6, self._create_action_buttons(p.productID))

    def _create_status_badge(self, status):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setAlignment(Qt.AlignCenter)
        layout.setContentsMargins(0,0,0,0)

        if status == "Out": color, bg = "#721c24", "#f8d7da"
        elif status == "Very Low" or status == "Low": color, bg = "#856404", "#fff3cd"
        else: color, bg = "#155724", "#d4edda"
            
        lbl = QLabel(status)
        lbl.setStyleSheet(f"background-color: {bg}; color: {color}; border-radius: 4px; padding: 5px 10px; font-weight: bold; font-size: 12px;")
        layout.addWidget(lbl)
        return widget

    def _create_action_buttons(self, product_id):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)
        layout.setAlignment(Qt.AlignCenter)
        
        btnRestock = QPushButton("+ Stock")
        btnRestock.setCursor(QCursor(Qt.PointingHandCursor))
        btnRestock.setStyleSheet("QPushButton { background-color: #d1fae5; color: #065f46; border: none; padding: 5px 10px; border-radius: 4px; font-weight: bold; font-size: 11px; } QPushButton:hover { background-color: #a7f3d0; }")
        btnRestock.clicked.connect(lambda: self.controller.handle_restock_click(product_id))

        btnEdit = QPushButton("Edit")
        btnEdit.setCursor(QCursor(Qt.PointingHandCursor))
        btnEdit.setStyleSheet("QPushButton { background-color: #e0f2fe; color: #075985; border: none; padding: 5px 10px; border-radius: 4px; font-weight: bold; font-size: 11px; } QPushButton:hover { background-color: #bae6fd; }")
        btnEdit.clicked.connect(lambda: self.controller.handle_edit_product(product_id))

        layout.addWidget(btnRestock)
        layout.addWidget(btnEdit)
        return widget

    def display_low_stock_alerts(self, low_stock_products):
        for i in reversed(range(self.alertLayout.count())): 
            self.alertLayout.itemAt(i).widget().setParent(None)

        if not low_stock_products:
            self.alertContainer.hide()
            return

        self.alertContainer.show()
        lblHeader = QLabel(f"⚠️ Low Stock Alert ({len(low_stock_products)} Items)")
        lblHeader.setStyleSheet("color: #856404; font-weight: bold; font-size: 14px; margin-bottom: 5px;")
        self.alertLayout.addWidget(lblHeader)

        for p in low_stock_products:
            lbl = QLabel(f"• {p.name} (Stok: {p.stock})")
            lbl.setStyleSheet("color: #856404; font-size: 13px;")
            self.alertLayout.addWidget(lbl)


class ProductFormDialog(QDialog):
    def __init__(self, parent=None, product=None):
        super().__init__(parent)
        self.setWindowTitle("Edit Inventory" if product else "Add New Product")
        self.setFixedWidth(400)
        self.setStyleSheet("background-color: white; font-family: 'Segoe UI', sans-serif;")
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        lbl = QLabel("Update Inventory")
        lbl.setStyleSheet("font-size: 18px; font-weight: bold; color: #0f5132;")
        layout.addWidget(lbl)

        form = QFormLayout()
        
        self.inpName = QLineEdit(); self.inpName.setReadOnly(True)
        self.inpCategory = QLineEdit(); self.inpCategory.setReadOnly(True)
        self.inpPrice = QDoubleSpinBox(); self.inpPrice.setRange(0, 100000000); self.inpPrice.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.inpStock = QSpinBox(); self.inpStock.setRange(0, 10000)

        def style_input(w): w.setStyleSheet("padding: 8px; border: 1px solid #ccc; border-radius: 4px; background: #fafafa;")

        style_input(self.inpName)
        style_input(self.inpCategory)
        style_input(self.inpPrice)
        style_input(self.inpStock)

        form.addRow("Product Name:", self.inpName)
        form.addRow("Category:", self.inpCategory)
        form.addRow("Price (Rp):", self.inpPrice)
        form.addRow("Stock Qty:", self.inpStock)

        layout.addLayout(form)

        btnLayout = QHBoxLayout()
        btnSave = QPushButton("Save Changes")
        btnSave.setCursor(QCursor(Qt.PointingHandCursor))
        btnSave.clicked.connect(self.accept)
        btnSave.setStyleSheet("background-color: #0f5132; color: white; padding: 10px; border-radius: 4px; font-weight: bold; border: none;")
        
        btnCancel = QPushButton("Cancel")
        btnCancel.setCursor(QCursor(Qt.PointingHandCursor))
        btnCancel.clicked.connect(self.reject)
        btnCancel.setStyleSheet("background-color: white; color: #333; padding: 10px; border: 1px solid #ccc; border-radius: 4px;")

        btnLayout.addWidget(btnCancel)
        btnLayout.addWidget(btnSave)
        layout.addLayout(btnLayout)

        if product:
            self.inpName.setText(product.name)
            self.inpCategory.setText(product.category)
            self.inpPrice.setValue(product.price)
            self.inpStock.setValue(product.stock)

    def get_data(self):
        return {
            "name": self.inpName.text(),
            "category": self.inpCategory.text(),
            "price": self.inpPrice.value(),
            "stock": self.inpStock.value()
        }