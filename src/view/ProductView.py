import sys
import os
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
    QPushButton, QTableWidget, QTableWidgetItem, QHeaderView, 
    QFrame, QMessageBox, QAbstractItemView, QDialog, QFormLayout,
    QComboBox, QSpinBox, QDoubleSpinBox, QCheckBox, QGraphicsDropShadowEffect,
    QAbstractSpinBox, QFileDialog
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QColor, QFont, QIcon, QPixmap, QCursor

# --- KONSTANTA WARNA ---
COLOR_PRIMARY = "#0f5132" # Disamakan dengan FormEmployee
COLOR_BG_MAIN = "#fcf8f5" # Disamakan dengan FormEmployee
COLOR_BG_WHITE = "#FFFFFF"
COLOR_BORDER = "#EBDDD7"
COLOR_TEXT_MAIN = "#2B2B2B"
COLOR_TEXT_MUTED = "rgba(43, 43, 43, 0.6)"

class ProductView(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
        self.deleteProduct = lambda pid: print(f"Delete requested for {pid}")
        self.editProduct = lambda pid: print(f"Edit requested for {pid}")

    def initUI(self):
        self.setWindowTitle("Product & Price Control")
        self.resize(1200, 800)
        self.setStyleSheet(f"background-color: {COLOR_BG_MAIN}; font-family: 'Segoe UI', sans-serif;")

        # --- MAIN LAYOUT (Full Window) ---
        mainLayout = QVBoxLayout()
        mainLayout.setContentsMargins(0, 0, 0, 0)
        mainLayout.setSpacing(0)
        self.setLayout(mainLayout)

        # --- 1. NAVIGATION HEADER (Standardized) ---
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

        # --- HEADER TEXT & ACTION ---
        headerLayout = QHBoxLayout()
        
        titleContainer = QWidget()
        titleVbox = QVBoxLayout(titleContainer)
        titleVbox.setContentsMargins(0,0,0,0)
        titleVbox.setSpacing(5)
        
        lblTitle = QLabel("Product & Price Control")
        lblTitle.setStyleSheet("font-size: 24px; font-weight: bold; color: #0f5132;")
        lblSubtitle = QLabel("Manage product details, pricing, and inventory status")
        lblSubtitle.setStyleSheet("font-size: 14px; color: #666;")

        titleVbox.addWidget(lblTitle)
        titleVbox.addWidget(lblSubtitle)

        self.btnAdd = QPushButton("+ Add Product")
        self.btnAdd.setFixedSize(140, 45)
        self.btnAdd.setCursor(Qt.PointingHandCursor)
        self.btnAdd.setStyleSheet(f"""
            QPushButton {{ background-color: {COLOR_PRIMARY}; color: white; font-weight: bold; border-radius: 5px; font-size: 14px; }}
            QPushButton:hover {{ background-color: #0a3622; }}
        """)

        headerLayout.addWidget(titleContainer)
        headerLayout.addStretch()
        headerLayout.addWidget(self.btnAdd)
        contentLayout.addLayout(headerLayout)

        # --- SEARCH BAR ---
        self.searchInput = QLineEdit()
        self.searchInput.setPlaceholderText("🔍  Search by product name, ID, or category...")
        self.searchInput.setFixedHeight(45)
        self.searchInput.setStyleSheet(f"""
            QLineEdit {{ border: 1px solid #ccc; border-radius: 5px; padding-left: 10px; background-color: #fafafa; font-size: 13px; }}
            QLineEdit:focus {{ border: 1px solid {COLOR_PRIMARY}; background-color: #fff; }}
        """)
        contentLayout.addWidget(self.searchInput)

        # --- TABLE ---
        tableContainer = QFrame()
        tableContainer.setStyleSheet("QFrame { background-color: white; border: 1px solid #e0e0e0; border-radius: 5px; }")
        tableLayout = QVBoxLayout(tableContainer)
        tableLayout.setContentsMargins(0, 0, 0, 0)
        tableLayout.setSpacing(0)

        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["Product ID", "Product Name", "Category", "Stock Qty", "Unit Price", "Status", "Actions"])
        self.table.setShowGrid(False)
        self.table.setAlternatingRowColors(True)
        self.table.setFrameShape(QFrame.NoFrame)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setFocusPolicy(Qt.NoFocus)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        header.setFixedHeight(50)
        header.setStyleSheet(f"QHeaderView::section {{ background-color: {COLOR_PRIMARY}; color: white; padding: 12px; font-weight: bold; border: none; }}")

        self.table.setStyleSheet(f"""
            QTableWidget {{ background-color: white; border: none; font-size: 14px; }}
            QTableWidget::item {{ padding-left: 10px; border-bottom: 1px solid #f0f0f0; color: #333; }}
            QTableWidget::item:selected {{ background-color: #eef5f0; color: {COLOR_PRIMARY}; }}
        """)

        self.lblEmpty = QLabel("No products found")
        self.lblEmpty.setAlignment(Qt.AlignCenter)
        self.lblEmpty.setStyleSheet("color: #666; font-size: 16px; padding: 40px;")
        self.lblEmpty.hide()

        tableLayout.addWidget(self.table)
        tableLayout.addWidget(self.lblEmpty)

        # Bottom Bar (Total Count)
        bottomBar = QFrame()
        bottomBar.setFixedHeight(50)
        bottomBar.setStyleSheet("border-top: 1px solid #e0e0e0; background-color: #fafafa; border-bottom-left-radius: 5px; border-bottom-right-radius: 5px;")
        bottomLayout = QHBoxLayout(bottomBar)
        bottomLayout.setContentsMargins(20, 0, 20, 0)
        
        self.lblTotal = QLabel("Total Products: 0")
        self.lblTotal.setStyleSheet("color: #666; font-size: 13px;")
        
        bottomLayout.addWidget(self.lblTotal)
        bottomLayout.addStretch()
        tableLayout.addWidget(bottomBar)

        contentLayout.addWidget(tableContainer)
        mainLayout.addWidget(contentWidget)

    def loadData(self, products):
        self.table.setRowCount(0)
        if not products:
            self.lblEmpty.show()
            self.table.hide()
            self.lblTotal.setText(f"Total Products: <b style='color:{COLOR_PRIMARY}'>0</b>")
            return
        
        self.lblEmpty.hide()
        self.table.show()
        self.lblTotal.setText(f"Total Products: <b style='color:{COLOR_PRIMARY}'>{len(products)}</b>")

        for rowIdx, prod in enumerate(products):
            self.table.insertRow(rowIdx)
            self.table.setRowHeight(rowIdx, 60)

            self.table.setCellWidget(rowIdx, 0, self._createIdBadge(prod.productID))
            
            nameItem = QTableWidgetItem(prod.name)
            nameItem.setFont(QFont("Segoe UI", 10, QFont.Bold))
            self.table.setItem(rowIdx, 1, nameItem)

            catItem = QTableWidgetItem(prod.category)
            catItem.setForeground(QColor("#666"))
            self.table.setItem(rowIdx, 2, catItem)

            self.table.setCellWidget(rowIdx, 3, self._createStockBadge(prod.stock))

            priceStr = f"Rp {prod.price:,.0f}".replace(",", ".")
            priceItem = QTableWidgetItem(priceStr)
            priceItem.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            priceItem.setForeground(QColor(COLOR_PRIMARY))
            priceItem.setFont(QFont("Segoe UI", 10, QFont.Bold))
            self.table.setItem(rowIdx, 4, priceItem)

            status = "Active" if prod.stock > 0 else "Inactive" 
            self.table.setCellWidget(rowIdx, 5, self._createStatusPill(status))
            self.table.setCellWidget(rowIdx, 6, self._createActionButtons(prod.productID))

    def _createIdBadge(self, pid):
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(10, 0, 0, 0)
        layout.setAlignment(Qt.AlignLeft)
        lbl = QLabel(f"P{pid:03d}")
        lbl.setStyleSheet("background-color: #e0f2f1; color: #004d40; padding: 4px 8px; border-radius: 4px; font-size: 12px; font-weight: bold;")
        layout.addWidget(lbl)
        return container

    def _createStockBadge(self, stock):
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 10, 0)
        layout.setAlignment(Qt.AlignRight)
        if stock < 20: bg, text = "#fee2e2", "#991b1b"
        elif stock < 50: bg, text = "#fef3c7", "#92400e"
        else: bg, text = "#d1fae5", "#065f46"
        lbl = QLabel(str(stock))
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet(f"background-color: {bg}; color: {text}; padding: 4px 10px; border-radius: 4px; font-weight: bold; font-size: 12px;")
        layout.addWidget(lbl)
        return container

    def _createStatusPill(self, status):
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setAlignment(Qt.AlignCenter)
        bg = COLOR_PRIMARY if status == "Active" else "#ccc"
        text = "white" if status == "Active" else "#555"
        lbl = QLabel(status)
        lbl.setStyleSheet(f"background-color: {bg}; color: {text}; padding: 4px 10px; border-radius: 10px; font-size: 11px; font-weight: bold;")
        layout.addWidget(lbl)
        return container

    def _createActionButtons(self, pid):
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignCenter)
        btnEdit = QPushButton("✏️") 
        btnEdit.setFixedSize(30, 30)
        btnEdit.setCursor(Qt.PointingHandCursor)
        btnEdit.setStyleSheet("QPushButton { background-color: #fff; border: 1px solid #ddd; border-radius: 4px; } QPushButton:hover { background-color: #f0f0f0; }")
        btnEdit.clicked.connect(lambda: self.editProduct(pid))
        
        btnDelete = QPushButton("🗑️")
        btnDelete.setFixedSize(30, 30)
        btnDelete.setCursor(Qt.PointingHandCursor)
        btnDelete.setStyleSheet("QPushButton { background-color: #fee2e2; border: none; border-radius: 4px; color: #991b1b; } QPushButton:hover { background-color: #fecaca; }")
        btnDelete.clicked.connect(lambda: self.deleteProduct(pid))
        
        layout.addWidget(btnEdit)
        layout.addWidget(btnDelete)
        return container

# ==========================================
# CUSTOM DIALOG (ProductFormDialog) - STYLING ADJUSTED
# ==========================================
class ProductFormDialog(QDialog):
    def __init__(self, parent=None, categories=None, product_data=None):
        super().__init__(parent)
        self.setWindowTitle("Edit Product" if product_data else "Add New Product")
        self.setFixedWidth(500)
        self.setStyleSheet("background-color: white; font-family: 'Segoe UI', sans-serif;")
        
        self.selected_image_path = None 
        self.current_image_path = product_data.imgPath if product_data else None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(20)

        lbl_title = QLabel("Edit Product" if product_data else "Add New Product")
        lbl_title.setStyleSheet(f"font-size: 20px; color: {COLOR_PRIMARY}; font-weight: bold;")
        layout.addWidget(lbl_title)

        form = QFormLayout()
        form.setSpacing(15)

        def create_label(text):
            l = QLabel(text)
            l.setStyleSheet("color: #333; font-weight: 500;")
            return l

        def style_input(widget):
            widget.setFixedHeight(40)
            widget.setStyleSheet("border: 1px solid #ccc; border-radius: 5px; padding-left: 10px; font-size: 13px; background: #fafafa;")

        # 1. Name
        form.addWidget(create_label("Product Name"))
        self.inpName = QLineEdit()
        style_input(self.inpName)
        form.addWidget(self.inpName)

        # 2. Category
        form.addWidget(create_label("Category"))
        self.inpCategory = QComboBox()
        style_input(self.inpCategory)
        if categories: self.inpCategory.addItems(categories)
        self.inpCategory.setEditable(True)
        form.addWidget(self.inpCategory)

        # 3. Stock & Price
        stockPriceLayout = QHBoxLayout()
        stockContainer = QVBoxLayout(); stockContainer.addWidget(create_label("Stock"))
        self.inpStock = QSpinBox(); self.inpStock.setRange(0, 99999); style_input(self.inpStock)
        stockContainer.addWidget(self.inpStock)
        
        priceContainer = QVBoxLayout(); priceContainer.addWidget(create_label("Price (IDR)"))
        self.inpPrice = QDoubleSpinBox(); self.inpPrice.setRange(0, 100000000); self.inpPrice.setButtonSymbols(QAbstractSpinBox.NoButtons); style_input(self.inpPrice)
        priceContainer.addWidget(self.inpPrice)

        stockPriceLayout.addLayout(stockContainer)
        stockPriceLayout.addLayout(priceContainer)
        form.addRow(stockPriceLayout)

        # 4. Image Upload
        form.addWidget(create_label("Product Image"))
        imgLayout = QHBoxLayout()
        self.lblImagePreview = QLabel("No Image")
        self.lblImagePreview.setFixedSize(80, 80)
        self.lblImagePreview.setAlignment(Qt.AlignCenter)
        self.lblImagePreview.setStyleSheet("border: 1px dashed #ccc; border-radius: 5px; color: #aaa;")
        
        self.btnUpload = QPushButton("Choose Image")
        self.btnUpload.setCursor(Qt.PointingHandCursor)
        self.btnUpload.setStyleSheet("background-color: #f0f0f0; border: 1px solid #ccc; border-radius: 5px; padding: 5px;")
        self.btnUpload.clicked.connect(self.browseImage)
        
        imgInfoLayout = QVBoxLayout()
        imgInfoLayout.addWidget(self.btnUpload)
        self.lblPath = QLabel("No file selected")
        self.lblPath.setStyleSheet("color: #999; font-size: 11px;")
        self.lblPath.setWordWrap(True)
        imgInfoLayout.addWidget(self.lblPath)
        imgLayout.addWidget(self.lblImagePreview)
        imgLayout.addLayout(imgInfoLayout)
        form.addRow(imgLayout)

        # 5. Status
        self.inpStatus = QCheckBox("Active Product")
        self.inpStatus.setChecked(True)
        self.inpStatus.setStyleSheet(f"QCheckBox {{ color: #333; }} QCheckBox::indicator:checked {{ background-color: {COLOR_PRIMARY}; border: 1px solid {COLOR_PRIMARY}; }}")
        form.addWidget(self.inpStatus)

        layout.addLayout(form)

        # Buttons
        btn_layout = QHBoxLayout()
        btn_cancel = QPushButton("Cancel")
        btn_cancel.setFixedSize(100, 40)
        btn_cancel.setStyleSheet("background-color: white; border: 1px solid #ccc; border-radius: 5px; color: #333;")
        btn_cancel.clicked.connect(self.reject)

        btn_save = QPushButton("Save Product")
        btn_save.setFixedHeight(40)
        btn_save.setStyleSheet(f"background-color: {COLOR_PRIMARY}; color: white; border-radius: 5px; font-weight: bold; border: none;")
        btn_save.clicked.connect(self.accept)

        btn_layout.addWidget(btn_cancel)
        btn_layout.addWidget(btn_save)
        layout.addLayout(btn_layout)

        if product_data:
            self.inpName.setText(product_data.name)
            self.inpCategory.setCurrentText(product_data.category)
            self.inpStock.setValue(product_data.stock)
            self.inpPrice.setValue(product_data.price)
            self.inpStatus.setChecked(product_data.stock > 0)
            if product_data.imgPath and os.path.exists(product_data.imgPath):
                 self._setPreview(product_data.imgPath)
                 self.lblPath.setText("Using current image")

    def browseImage(self):
        fname, _ = QFileDialog.getOpenFileName(self, 'Open file', '.', "Image files (*.jpg *.png *.jpeg)")
        if fname:
            self.selected_image_path = fname 
            self.lblPath.setText(os.path.basename(fname)) 
            self._setPreview(fname)

    def _setPreview(self, path):
        pixmap = QPixmap(path)
        if not pixmap.isNull():
            self.lblImagePreview.setPixmap(pixmap.scaled(80, 80, Qt.KeepAspectRatio, Qt.SmoothTransformation))
            self.lblImagePreview.setText("") 
        
    def getData(self):
        return {
            "name": self.inpName.text(),
            "category": self.inpCategory.currentText(),
            "stock": self.inpStock.value(),
            "price": self.inpPrice.value(),
            "status": "Active" if self.inpStatus.isChecked() else "Inactive",
            "selected_image_path": self.selected_image_path 
        }