import sys
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
    QPushButton, QTableWidget, QTableWidgetItem, QHeaderView, 
    QFrame, QMessageBox, QAbstractItemView, QDialog, QFormLayout,
    QComboBox, QSpinBox, QDoubleSpinBox, QCheckBox, QGraphicsDropShadowEffect,
    QAbstractSpinBox
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QColor, QFont, QIcon, QPixmap

# --- KONSTANTA WARNA (Sesuai React) ---
COLOR_PRIMARY = "#006C3F"
COLOR_BG_MAIN = "#F8F8F8"
COLOR_BG_WHITE = "#FFFFFF"
COLOR_BORDER = "#EBDDD7"
COLOR_TEXT_MAIN = "#2B2B2B"
COLOR_TEXT_MUTED = "rgba(43, 43, 43, 0.6)"

class ProductView(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
        # Placeholder callback (akan di-override oleh Controller)
        self.deleteProduct = lambda pid: print(f"Delete requested for {pid}")
        self.editProduct = lambda pid: print(f"Edit requested for {pid}")

    def initUI(self):
        self.setWindowTitle("Product & Price Control")
        self.resize(1200, 800)
        self.setStyleSheet(f"background-color: {COLOR_BG_MAIN}; font-family: 'Segoe UI', sans-serif;")

        # Layout Utama
        mainLayout = QVBoxLayout()
        mainLayout.setContentsMargins(0, 0, 0, 0)
        mainLayout.setSpacing(0)
        self.setLayout(mainLayout)

        # ==========================================
        # 1. HEADER (White Bar with Shadow)
        # ==========================================
        headerFrame = QFrame()
        headerFrame.setStyleSheet(f"""
            QFrame {{
                background-color: {COLOR_BG_WHITE};
                border-bottom: 2px solid {COLOR_BORDER};
            }}
        """)
        headerFrame.setFixedHeight(80)
        
        # Shadow Effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(8)
        shadow.setColor(QColor(0, 0, 0, 10))
        shadow.setOffset(0, 2)
        # headerFrame.setGraphicsEffect(shadow) # Optional: kadang berat di rendering

        headerLayout = QHBoxLayout(headerFrame)
        headerLayout.setContentsMargins(32, 0, 32, 0)

        # Back Button
        self.btnBack = QPushButton("←  Back to Dashboard")
        self.btnBack.setCursor(Qt.PointingHandCursor)
        self.btnBack.setStyleSheet(f"""
            QPushButton {{
                color: {COLOR_PRIMARY};
                font-weight: 600;
                font-size: 14px;
                border: none;
                background: transparent;
                text-align: left;
            }}
            QPushButton:hover {{ color: #004D40; }}
        """)

        # Separator & Logo Placeholder
        separator = QFrame()
        separator.setFixedSize(1, 32)
        separator.setStyleSheet(f"background-color: {COLOR_BORDER};")
        
        lblLogo = QLabel()
        
        # Ganti string di bawah ini dengan lokasi file gambar Anda
        # Tips: Gunakan r"path" atau forward slash (/) agar aman di Windows
        logo_path = r"C:\\Users\\Naufal\\OneDrive\\Documents\\SEMESTER_3\\RPL\\Tubes\\IF2150-2025-K01-G06-Casync\\img\\Logo.png" 
        
        pixmap = QPixmap(logo_path)

        if not pixmap.isNull():
            # Mengubah ukuran gambar agar pas di header (misal tinggi 40px)
            # Qt.SmoothTransformation membuat gambar tidak pecah saat di-resize
            scaled_pixmap = pixmap.scaledToHeight(40, Qt.SmoothTransformation)
            lblLogo.setPixmap(scaled_pixmap)
            
            # Margin kiri tetap dipertahankan, tapi font/color dihapus karena ini gambar
            lblLogo.setStyleSheet("margin-left: 10px;")
        else:
            # Fallback jika gambar tidak ditemukan/path salah
            lblLogo.setText("ca//sync")
            lblLogo.setStyleSheet(f"color: {COLOR_PRIMARY}; font-weight: 900; font-size: 20px; margin-left: 10px;")

        headerLayout.addWidget(self.btnBack)
        headerLayout.addSpacing(15)
        headerLayout.addWidget(separator)
        headerLayout.addWidget(lblLogo)
        headerLayout.addStretch()

        mainLayout.addWidget(headerFrame)

        # ==========================================
        # 2. MAIN CONTENT AREA
        # ==========================================
        contentWidget = QWidget()
        contentLayout = QVBoxLayout(contentWidget)
        contentLayout.setContentsMargins(32, 32, 32, 32)
        contentLayout.setSpacing(24)

        # --- Title & Add Button Section ---
        topBar = QHBoxLayout()

        # Title Text (Menggunakan Georgia untuk meniru font serif Recoleta)
        titleContainer = QWidget()
        titleVbox = QVBoxLayout(titleContainer)
        titleVbox.setContentsMargins(0,0,0,0)
        titleVbox.setSpacing(4)
        
        lblTitle = QLabel("Product & Price Control")
        lblTitle.setStyleSheet(f"font-family: 'Georgia', serif; font-size: 30px; color: {COLOR_PRIMARY}; font-weight: bold;")
        
        lblSubtitle = QLabel("Manage product details, pricing, and inventory status")
        lblSubtitle.setStyleSheet(f"font-size: 14px; color: {COLOR_TEXT_MUTED};")

        titleVbox.addWidget(lblTitle)
        titleVbox.addWidget(lblSubtitle)

        # Add Product Button
        self.btnAdd = QPushButton("+ Add Product")
        self.btnAdd.setFixedSize(140, 48)
        self.btnAdd.setCursor(Qt.PointingHandCursor)
        self.btnAdd.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLOR_PRIMARY};
                color: white;
                font-weight: 600;
                border-radius: 12px;
                font-size: 14px;
            }}
            QPushButton:hover {{ background-color: #005a34; }}
        """)

        topBar.addWidget(titleContainer)
        topBar.addStretch()
        topBar.addWidget(self.btnAdd)

        contentLayout.addLayout(topBar)

        # --- Search Bar ---
        self.searchInput = QLineEdit()
        self.searchInput.setPlaceholderText("🔍  Search by product name, ID, or category...")
        self.searchInput.setFixedHeight(48)
        self.searchInput.setFixedWidth(450)
        self.searchInput.setStyleSheet(f"""
            QLineEdit {{
                border: 2px solid {COLOR_BORDER};
                border-radius: 12px;
                padding-left: 16px;
                background-color: {COLOR_BG_WHITE};
                font-size: 14px;
                color: {COLOR_TEXT_MAIN};
            }}
            QLineEdit:focus {{ border: 2px solid {COLOR_PRIMARY}; }}
        """)
        
        contentLayout.addWidget(self.searchInput)

        # ==========================================
        # 3. TABLE SECTION (Rounded Container)
        # ==========================================
        tableContainer = QFrame()
        tableContainer.setStyleSheet(f"""
            QFrame {{
                background-color: {COLOR_BG_WHITE};
                border: 2px solid {COLOR_BORDER};
                border-radius: 16px;
            }}
        """)
        tableLayout = QVBoxLayout(tableContainer)
        tableLayout.setContentsMargins(0, 0, 0, 0)
        tableLayout.setSpacing(0)

        # Table Widget
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "Product ID", "Product Name", "Category", "Stock Qty", "Unit Price", "Status", "Actions"
        ])
        self.table.setShowGrid(False)
        self.table.setAlternatingRowColors(True)
        self.table.setFrameShape(QFrame.NoFrame)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setFocusPolicy(Qt.NoFocus)

        # Header Styling (Green Header)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents) # ID
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents) # Stock
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents) # Status
        header.setSectionResizeMode(6, QHeaderView.ResizeToContents) # Actions
        header.setFixedHeight(50)
        header.setStyleSheet(f"""
            QHeaderView::section {{
                background-color: {COLOR_PRIMARY};
                color: white;
                padding-left: 15px;
                padding-right: 15px;
                font-weight: 600;
                font-size: 13px;
                border: none;
            }}
        """)

        # General Table Item Styling
        self.table.setStyleSheet(f"""
            QTableWidget {{
                background-color: white;
                border-radius: 14px;
                gridline-color: transparent;
            }}
            QTableWidget::item {{
                padding: 10px;
                border-bottom: 1px solid #f0f0f0;
                color: {COLOR_TEXT_MAIN};
            }}
            QTableWidget::item:selected {{
                background-color: rgba(235, 221, 215, 0.3); /* EBDDD7 with opacity */
                color: {COLOR_TEXT_MAIN};
            }}
        """)

        # Empty State Label (Shown when rows = 0)
        self.lblEmpty = QLabel("No products found")
        self.lblEmpty.setAlignment(Qt.AlignCenter)
        self.lblEmpty.setStyleSheet(f"color: {COLOR_TEXT_MUTED}; font-size: 16px; padding: 40px;")
        self.lblEmpty.hide()

        tableLayout.addWidget(self.table)
        tableLayout.addWidget(self.lblEmpty)

        # Bottom Info Bar
        bottomBar = QFrame()
        bottomBar.setFixedHeight(50)
        bottomBar.setStyleSheet(f"""
            background-color: {COLOR_BG_MAIN}; 
            border-top: 2px solid {COLOR_BORDER};
            border-bottom-left-radius: 14px;
            border-bottom-right-radius: 14px;
        """)
        bottomLayout = QHBoxLayout(bottomBar)
        bottomLayout.setContentsMargins(24, 0, 24, 0)
        
        self.lblTotal = QLabel("Total Products: 0")
        self.lblTotal.setStyleSheet(f"color: {COLOR_TEXT_MUTED}; font-size: 13px;")
        
        # Last updated placeholder
        from datetime import datetime
        now = datetime.now().strftime("%d %B %Y, %H:%M")
        lblUpdated = QLabel(f"Last Updated: <b>{now}</b>")
        lblUpdated.setStyleSheet(f"color: {COLOR_TEXT_MUTED}; font-size: 13px;")

        bottomLayout.addWidget(self.lblTotal)
        bottomLayout.addStretch()
        bottomLayout.addWidget(lblUpdated)

        tableLayout.addWidget(bottomBar)

        contentLayout.addWidget(tableContainer)
        mainLayout.addWidget(contentWidget)

    # =========================================
    # LOGIC: Load Data
    # =========================================
    def loadData(self, products):
        """Menerima list objek Product dari Controller"""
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
            self.table.setRowHeight(rowIdx, 70) # Tinggi baris agak besar seperti di desain

            # 1. Product ID (Pill Style)
            self.table.setCellWidget(rowIdx, 0, self._createIdBadge(prod.productID))

            # 2. Name
            nameItem = QTableWidgetItem(prod.name)
            nameItem.setFont(QFont("Segoe UI", 10, QFont.Bold))
            self.table.setItem(rowIdx, 1, nameItem)

            # 3. Category
            catItem = QTableWidgetItem(prod.category)
            catItem.setForeground(QColor("#666"))
            self.table.setItem(rowIdx, 2, catItem)

            # 4. Stock (Colored Background)
            self.table.setCellWidget(rowIdx, 3, self._createStockBadge(prod.stock))

            # 5. Price (Green text)
            priceStr = f"Rp {prod.price:,.0f}".replace(",", ".")
            priceItem = QTableWidgetItem(priceStr)
            priceItem.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            priceItem.setForeground(QColor(COLOR_PRIMARY))
            priceItem.setFont(QFont("Segoe UI", 10, QFont.Bold))
            self.table.setItem(rowIdx, 4, priceItem)

            # 6. Status (Active/Inactive Pill)
            # Logika: Jika stock > 0 dianggap active, atau sesuaikan dengan field DB Anda
            status = "Active" if prod.stock > 0 else "Inactive" 
            self.table.setCellWidget(rowIdx, 5, self._createStatusPill(status))

            # 7. Actions (Edit/Delete Buttons)
            self.table.setCellWidget(rowIdx, 6, self._createActionButtons(prod.productID))

    # --- Widget Helpers (Private) ---

    def _createIdBadge(self, pid):
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(10, 0, 0, 0)
        layout.setAlignment(Qt.AlignLeft)
        
        lbl = QLabel(f"P{pid:03d}")
        lbl.setStyleSheet("""
            background-color: rgba(242, 202, 30, 0.2); 
            color: #2B2B2B;
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 12px;
            font-weight: bold;
        """)
        layout.addWidget(lbl)
        return container

    def _createStockBadge(self, stock):
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 10, 0)
        layout.setAlignment(Qt.AlignRight)

        # Logic warna sesuai React Code
        if stock < 20:
            bg, text = "#FEE2E2", "#B91C1C" # Red
        elif stock < 50:
            bg, text = "#FEF3C7", "#B45309" # Yellow
        else:
            bg, text = "#D1FAE5", "#047857" # Green

        lbl = QLabel(str(stock))
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet(f"""
            background-color: {bg}; color: {text};
            padding: 4px 12px; border-radius: 8px;
            font-weight: bold; font-size: 12px;
        """)
        layout.addWidget(lbl)
        return container

    def _createStatusPill(self, status):
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setAlignment(Qt.AlignCenter)
        
        bg = COLOR_PRIMARY if status == "Active" else COLOR_BORDER
        text = "white" if status == "Active" else COLOR_TEXT_MAIN
        
        lbl = QLabel(status)
        lbl.setStyleSheet(f"""
            background-color: {bg}; color: {text};
            padding: 4px 12px; border-radius: 12px;
            font-size: 11px; font-weight: 600;
        """)
        layout.addWidget(lbl)
        return container

    def _createActionButtons(self, pid):
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignCenter)

        # Edit Button (Icon Pencil)
        btnEdit = QPushButton("✏️") 
        btnEdit.setFixedSize(32, 32)
        btnEdit.setCursor(Qt.PointingHandCursor)
        btnEdit.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent; border-radius: 8px; color: {COLOR_PRIMARY};
            }}
            QPushButton:hover {{ background-color: rgba(242, 202, 30, 0.2); }}
        """)
        btnEdit.clicked.connect(lambda: self.editProduct(pid)) # Bisa di connect controller

        # Delete Button (Icon Trash)
        btnDelete = QPushButton("🗑️")
        btnDelete.setFixedSize(32, 32)
        btnDelete.setCursor(Qt.PointingHandCursor)
        btnDelete.setStyleSheet("""
            QPushButton {
                background-color: transparent; border-radius: 8px; color: #DC2626;
            }
            QPushButton:hover { background-color: #FEE2E2; }
        """)
        btnDelete.clicked.connect(lambda: self.deleteProduct(pid))

        layout.addWidget(btnEdit)
        layout.addWidget(btnDelete)
        return container

# ==========================================
# CUSTOM DIALOG (Pop-up Add/Edit)
# ==========================================
class ProductFormDialog(QDialog):
    def __init__(self, parent=None, categories=None, product_data=None):
        super().__init__(parent)
        self.setWindowTitle("Edit Product" if product_data else "Add New Product")
        self.setFixedWidth(450)
        self.setStyleSheet(f"background-color: {COLOR_BG_WHITE};")
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(20)

        # Title
        lbl_title = QLabel("Edit Product" if product_data else "Add New Product")
        lbl_title.setStyleSheet(f"font-family: 'Georgia', serif; font-size: 24px; color: {COLOR_PRIMARY}; font-weight: bold;")
        layout.addWidget(lbl_title)

        form = QVBoxLayout()
        form.setSpacing(15)

        # Inputs Helper
        def create_label(text):
            l = QLabel(text)
            l.setStyleSheet(f"color: {COLOR_TEXT_MAIN}; font-weight: 500;")
            return l

        def style_input(widget):
            widget.setFixedHeight(44)
            widget.setStyleSheet(f"""
                border: 2px solid {COLOR_BORDER}; border-radius: 12px;
                padding-left: 10px; font-size: 14px; background: white;
            """)

        # 1. Name
        form.addWidget(create_label("Product Name"))
        self.inpName = QLineEdit()
        self.inpName.setPlaceholderText("Enter product name")
        style_input(self.inpName)
        form.addWidget(self.inpName)

        # 2. Category
        form.addWidget(create_label("Category"))
        self.inpCategory = QComboBox()
        style_input(self.inpCategory)
        if categories:
            self.inpCategory.addItems(categories)
        self.inpCategory.setEditable(True)
        form.addWidget(self.inpCategory)

        # 3. Stock
        form.addWidget(create_label("Stock Quantity"))
        self.inpStock = QSpinBox()
        self.inpStock.setRange(0, 99999)
        style_input(self.inpStock)
        form.addWidget(self.inpStock)

        # 4. Price
        form.addWidget(create_label("Unit Price (IDR)"))
        self.inpPrice = QDoubleSpinBox()
        self.inpPrice.setRange(0, 100000000)
        self.inpPrice.setButtonSymbols(QAbstractSpinBox.NoButtons) # Hide spinners
        style_input(self.inpPrice)
        form.addWidget(self.inpPrice)

        # 5. Status Switch (Styled Checkbox)
        status_container = QFrame()
        status_container.setStyleSheet(f"background-color: {COLOR_BG_MAIN}; border-radius: 12px; padding: 10px;")
        status_layout = QHBoxLayout(status_container)
        
        status_info = QVBoxLayout()
        lbl_stat = QLabel("Product Status")
        lbl_stat.setStyleSheet("font-weight: bold;")
        lbl_desc = QLabel("Product is available for sale")
        lbl_desc.setStyleSheet(f"color: {COLOR_TEXT_MUTED}; font-size: 11px;")
        status_info.addWidget(lbl_stat)
        status_info.addWidget(lbl_desc)

        self.inpStatus = QCheckBox("Active")
        self.inpStatus.setChecked(True)
        self.inpStatus.setStyleSheet(f"""
            QCheckBox::indicator {{ width: 40px; height: 20px; border-radius: 10px; }}
            QCheckBox::indicator:checked {{ background-color: {COLOR_PRIMARY}; }}
            QCheckBox::indicator:unchecked {{ background-color: #ccc; }}
        """)
        
        status_layout.addLayout(status_info)
        status_layout.addStretch()
        status_layout.addWidget(self.inpStatus)
        form.addWidget(status_container)

        layout.addLayout(form)

        # Buttons
        btn_layout = QHBoxLayout()
        btn_cancel = QPushButton("Cancel")
        btn_cancel.setFixedSize(100, 44)
        btn_cancel.setCursor(Qt.PointingHandCursor)
        btn_cancel.setStyleSheet(f"""
            background-color: white; border: 2px solid {COLOR_BORDER}; 
            border-radius: 12px; font-weight: 600; color: {COLOR_TEXT_MAIN};
        """)
        btn_cancel.clicked.connect(self.reject)

        btn_save = QPushButton("Save Product")
        btn_save.setFixedHeight(44)
        btn_save.setCursor(Qt.PointingHandCursor)
        btn_save.setStyleSheet(f"""
            background-color: {COLOR_PRIMARY}; color: white; 
            border-radius: 12px; font-weight: 600; border: none;
        """)
        btn_save.clicked.connect(self.accept)

        btn_layout.addWidget(btn_cancel)
        btn_layout.addWidget(btn_save)
        layout.addLayout(btn_layout)

        if product_data:
            self.inpName.setText(product_data.name)
            self.inpCategory.setCurrentText(product_data.category)
            self.inpStock.setValue(product_data.stock)
            self.inpPrice.setValue(product_data.price)
            
            is_active = product_data.stock > 0 
            self.inpStatus.setChecked(is_active)

    def getData(self):
        return {
            "name": self.inpName.text(),
            "category": self.inpCategory.currentText(),
            "stock": self.inpStock.value(),
            "price": self.inpPrice.value(),
            "status": "Active" if self.inpStatus.isChecked() else "Inactive",
            "imgPath": ""
        }