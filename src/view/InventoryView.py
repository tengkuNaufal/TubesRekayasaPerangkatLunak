# FILE: src/view/InventoryView.py
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit, 
    QFrame, QAbstractItemView, QDialog, QFormLayout, QSpinBox, 
    QDoubleSpinBox, QMessageBox, QGraphicsDropShadowEffect, QScrollArea
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QFont, QIcon

class InventoryView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Inventory Management")
        self.resize(1100, 700)
        self.setStyleSheet("background-color: #F8F9FA; font-family: 'Segoe UI', sans-serif;")

        mainLayout = QVBoxLayout(self)
        mainLayout.setContentsMargins(30, 30, 30, 30)
        mainLayout.setSpacing(20)

        # --- HEADER ---
        headerLayout = QHBoxLayout()
        lblTitle = QLabel("Inventory Management")
        lblTitle.setStyleSheet("font-size: 24px; font-weight: bold; color: #104E3A;")
        
        self.searchBar = QLineEdit()
        self.searchBar.setPlaceholderText("🔍 Search products...")
        self.searchBar.setFixedWidth(300)
        self.searchBar.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #ccc;")
        self.searchBar.textChanged.connect(self.controller.handle_search)

        self.btnAdd = QPushButton("+ Add Product")
        self.btnAdd.setCursor(Qt.PointingHandCursor)
        self.btnAdd.setStyleSheet("background-color: #104E3A; color: white; padding: 10px 15px; border-radius: 8px; font-weight: bold;")
        self.btnAdd.clicked.connect(self.controller.handle_add_new_stock)

        headerLayout.addWidget(lblTitle)
        headerLayout.addStretch()
        headerLayout.addWidget(self.searchBar)
        headerLayout.addWidget(self.btnAdd)
        mainLayout.addLayout(headerLayout)

        # --- ALERT AREA (Low Stock) ---
        self.alertContainer = QFrame()
        self.alertContainer.setStyleSheet("background-color: #FFF3CD; border: 1px solid #FFEEBA; border-radius: 10px;")
        self.alertContainer.hide() # Hidden by default
        self.alertLayout = QVBoxLayout(self.alertContainer)
        mainLayout.addWidget(self.alertContainer)

        # --- TABLE ---
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Product Name", "Category", "Price", "Stock", "Status", "Actions"])
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setStyleSheet("""
            QTableWidget { background-color: white; border-radius: 10px; border: 1px solid #ddd; }
            QHeaderView::section { background-color: #104E3A; color: white; padding: 10px; border: none; }
        """)
        mainLayout.addWidget(self.table)

    def display_all_products(self, products):
        self.table.setRowCount(0)
        for row, p in enumerate(products):
            self.table.insertRow(row)
            self.table.setRowHeight(row, 60)

            # ID
            self.table.setItem(row, 0, QTableWidgetItem(self.controller.get_product_id_string(p.productID)))
            # Name
            self.table.setItem(row, 1, QTableWidgetItem(p.name))
            # Category
            self.table.setItem(row, 2, QTableWidgetItem(p.category))
            # Price
            self.table.setItem(row, 3, QTableWidgetItem(f"Rp {p.price:,.0f}"))
            # Stock
            self.table.setItem(row, 4, QTableWidgetItem(str(p.stock)))
            
            # Status Badge
            status = self.controller.get_product_status(p)
            self.table.setCellWidget(row, 5, self._create_status_badge(status))

            # Actions
            self.table.setCellWidget(row, 6, self._create_action_buttons(p.productID))

    def _create_status_badge(self, status):
        lbl = QLabel(status)
        lbl.setAlignment(Qt.AlignCenter)
        if status == "Out":
            color, bg = "#721c24", "#f8d7da"
        elif status == "Very Low":
            color, bg = "#856404", "#fff3cd"
        elif status == "Low":
            color, bg = "#856404", "#fff3cd"
        else:
            color, bg = "#155724", "#d4edda"
            
        lbl.setStyleSheet(f"background-color: {bg}; color: {color}; border-radius: 10px; padding: 5px; font-weight: bold;")
        return lbl

    def _create_action_buttons(self, product_id):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        btnRestock = QPushButton("➕")
        btnRestock.setToolTip("Restock (+10)")
        btnRestock.setStyleSheet("border: none; color: #104E3A; font-weight: bold;")
        btnRestock.clicked.connect(lambda: self.controller.handle_restock_click(product_id))

        btnEdit = QPushButton("✏️")
        btnEdit.setStyleSheet("border: none; color: blue;")
        btnEdit.clicked.connect(lambda: self.controller.handle_edit_product(product_id))

        btnDel = QPushButton("🗑️")
        btnDel.setStyleSheet("border: none; color: red;")
        btnDel.clicked.connect(lambda: self.controller.handle_delete_product(product_id))

        layout.addWidget(btnRestock)
        layout.addWidget(btnEdit)
        layout.addWidget(btnDel)
        return widget

    def display_low_stock_alerts(self, low_stock_products):
        # Bersihkan alert lama
        for i in reversed(range(self.alertLayout.count())): 
            self.alertLayout.itemAt(i).widget().setParent(None)

        if not low_stock_products:
            self.alertContainer.hide()
            return

        self.alertContainer.show()
        lblHeader = QLabel(f"⚠️ Low Stock Alert ({len(low_stock_products)} Items)")
        lblHeader.setStyleSheet("color: #856404; font-weight: bold; margin-bottom: 5px;")
        self.alertLayout.addWidget(lblHeader)

        for p in low_stock_products:
            lbl = QLabel(f"• {p.name} (Stok: {p.stock})")
            lbl.setStyleSheet("color: #856404;")
            self.alertLayout.addWidget(lbl)


class ProductFormDialog(QDialog):
    def __init__(self, parent=None, product=None):
        super().__init__(parent)
        self.setWindowTitle("Edit Product" if product else "Add New Product")
        self.setFixedWidth(400)
        self.setStyleSheet("background-color: white;")
        
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.inpName = QLineEdit()
        self.inpCategory = QLineEdit() # Bisa diganti QComboBox jika mau fix category
        self.inpPrice = QDoubleSpinBox(); self.inpPrice.setRange(0, 100000000)
        self.inpStock = QSpinBox(); self.inpStock.setRange(0, 10000)

        form.addRow("Product Name:", self.inpName)
        form.addRow("Category:", self.inpCategory)
        form.addRow("Price (Rp):", self.inpPrice)
        form.addRow("Stock:", self.inpStock)

        layout.addLayout(form)

        btnLayout = QHBoxLayout()
        btnSave = QPushButton("Save")
        btnSave.clicked.connect(self.accept)
        btnSave.setStyleSheet("background-color: #104E3A; color: white; padding: 8px;")
        
        btnCancel = QPushButton("Cancel")
        btnCancel.clicked.connect(self.reject)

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