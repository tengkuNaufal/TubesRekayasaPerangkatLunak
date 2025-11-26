import sys
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
    QPushButton, QTableWidget, QTableWidgetItem, QHeaderView, 
    QFrame, QAbstractItemView, QDialog, QFormLayout, QSpinBox, 
    QGraphicsDropShadowEffect
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QFont, QPixmap
import os


COLOR_PRIMARY = "#006C3F"
COLOR_BG_MAIN = "#fcf8f5"
COLOR_BG_WHITE = "#FFFFFF"
COLOR_BORDER = "#EBDDD7"
COLOR_TEXT_MAIN = "#2B2B2B"
COLOR_TEXT_MUTED = "rgba(43, 43, 43, 0.6)"

class MemberView(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
        # Callbacks (Akan di-connect oleh Controller)
        self.editMember = lambda mid: print(f"Edit {mid}")
        self.deleteMember = lambda mid: print(f"Delete {mid}")

    def initUI(self):
        self.setWindowTitle("Member Loyalty Management")
        self.resize(1100, 750)
        self.setStyleSheet(f"background-color: {COLOR_BG_MAIN}; font-family: 'Segoe UI', sans-serif;")

        # Main Layout
        mainLayout = QVBoxLayout()
        mainLayout.setContentsMargins(0, 0, 0, 0)
        mainLayout.setSpacing(0)
        self.setLayout(mainLayout)

        # ==========================
        # 1. HEADER SECTION
        # ==========================
        headerFrame = QFrame()
        headerFrame.setFixedHeight(80)
        headerFrame.setStyleSheet(f"background-color: {COLOR_BG_WHITE}; border-bottom: 2px solid {COLOR_BORDER};")
        
        headerLayout = QHBoxLayout(headerFrame)
        headerLayout.setContentsMargins(32, 0, 32, 0)

        # Back Button
        self.btnBack = QPushButton("←  Back to Dashboard")
        self.btnBack.setCursor(Qt.PointingHandCursor)
        self.btnBack.setStyleSheet(f"border: none; background: transparent; color: {COLOR_PRIMARY}; font-weight: 600; font-size: 14px;")

        # --- LOGO IMAGE ---
        #lblLogo = QLabel()
        
        # Mencari path gambar logo relatif dari file ini
        #current_dir = os.path.dirname(os.path.abspath(__file__))
        #logo_path = os.path.join(current_dir, "../assets/logo.png")
    
        #pixmap = QPixmap(logo_path)
        #scaled_pixmap = pixmap.scaledToHeight(60, Qt.SmoothTransformation)
        #lblLogo.setPixmap(scaled_pixmap)
        #lblLogo.setStyleSheet("margin-left: 5px;")
        
        # Separator
        sep = QFrame()
        sep.setFixedSize(1, 30)
        sep.setStyleSheet(f"background-color: {COLOR_BORDER};")

        headerLayout.addWidget(self.btnBack)
        headerLayout.addSpacing(10)
        headerLayout.addWidget(sep)
        #headerLayout.addWidget(lblLogo)
        headerLayout.addStretch()
        
        mainLayout.addWidget(headerFrame)

        # ==========================
        # 2. CONTENT SECTION
        # ==========================
        contentWidget = QWidget()
        contentLayout = QVBoxLayout(contentWidget)
        contentLayout.setContentsMargins(32, 32, 32, 32)
        contentLayout.setSpacing(24)

        # Title Bar
        topBar = QHBoxLayout()
        
        titleBox = QVBoxLayout()
        lblTitle = QLabel("Member Loyalty Control")
        lblTitle.setStyleSheet(f"font-family: 'Segoe UI', serif; font-size: 24px; color: {COLOR_PRIMARY}; font-weight: bold;")
        lblDesc = QLabel("Manage registered members, phone numbers, and loyalty points.")
        lblDesc.setStyleSheet(f"color: {COLOR_TEXT_MUTED}; font-size: 14px;")
        titleBox.addWidget(lblTitle)
        titleBox.addWidget(lblDesc)

        # Add Button
        self.btnAdd = QPushButton("+ Add Member")
        self.btnAdd.setFixedSize(150, 48)
        self.btnAdd.setCursor(Qt.PointingHandCursor)
        self.btnAdd.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLOR_PRIMARY}; color: white; border-radius: 12px; font-weight: bold; font-size: 14px;
            }}
            QPushButton:hover {{ background-color: #005a34; }}
        """)

        topBar.addLayout(titleBox)
        topBar.addStretch()
        topBar.addWidget(self.btnAdd)
        contentLayout.addLayout(topBar)

        # Search Bar
        self.searchInput = QLineEdit()
        self.searchInput.setPlaceholderText("🔍  Search by member name or phone number...")
        self.searchInput.setFixedHeight(48)
        self.searchInput.setFixedWidth(450)
        self.searchInput.setStyleSheet(f"""
            QLineEdit {{
                border: 2px solid {COLOR_BORDER}; border-radius: 12px; padding-left: 16px; 
                background-color: {COLOR_BG_WHITE}; font-size: 14px; color: {COLOR_TEXT_MAIN};
            }}
            QLineEdit:focus {{ border: 2px solid {COLOR_PRIMARY}; }}
        """)
        contentLayout.addWidget(self.searchInput)

        # ==========================
        # 3. TABLE SECTION
        # ==========================
        tableFrame = QFrame()
        tableFrame.setStyleSheet(f"background-color: {COLOR_BG_WHITE}; border: 2px solid {COLOR_BORDER}; border-radius: 16px;")
        tableLayout = QVBoxLayout(tableFrame)
        tableLayout.setContentsMargins(0, 0, 0, 0)
        tableLayout.setSpacing(0)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Member Name", "Phone Number", "Loyalty Points", "Actions"])
        
        # Table Styling
        self.table.setShowGrid(False)
        self.table.setAlternatingRowColors(True)
        self.table.setFrameShape(QFrame.NoFrame)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setFocusPolicy(Qt.NoFocus)

        # Header Style
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents) # ID Kecil
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents) # Action Kecil
        header.setFixedHeight(50)
        header.setStyleSheet(f"""
            QHeaderView::section {{
                background-color: {COLOR_PRIMARY}; color: white; padding: 0 15px;
                font-weight: 600; border: none; font-size: 13px;
            }}
        """)

        # Cell Style
        self.table.setStyleSheet(f"""
            QTableWidget {{ background-color: white; border-radius: 14px; }}
            QTableWidget::item {{ padding: 10px; border-bottom: 1px solid #f0f0f0; color: {COLOR_TEXT_MAIN}; }}
            QTableWidget::item:selected {{ background-color: rgba(0, 108, 63, 0.1); color: {COLOR_TEXT_MAIN}; }}
        """)

        # Empty State
        self.lblEmpty = QLabel("No members found")
        self.lblEmpty.setAlignment(Qt.AlignCenter)
        self.lblEmpty.setStyleSheet(f"color: {COLOR_TEXT_MUTED}; padding: 40px; font-size: 16px;")
        self.lblEmpty.hide()

        tableLayout.addWidget(self.table)
        tableLayout.addWidget(self.lblEmpty)
        
        # Bottom Info
        bottomBar = QFrame()
        bottomBar.setFixedHeight(50)
        bottomBar.setStyleSheet(f"background-color: {COLOR_BG_MAIN}; border-top: 2px solid {COLOR_BORDER}; border-bottom-left-radius: 14px; border-bottom-right-radius: 14px;")
        bottomLayout = QHBoxLayout(bottomBar)
        bottomLayout.setContentsMargins(20,0,20,0)
        
        self.lblTotal = QLabel("Total Members: 0")
        self.lblTotal.setStyleSheet(f"color: {COLOR_TEXT_MUTED}; font-weight: bold;")
        bottomLayout.addWidget(self.lblTotal)
        
        tableLayout.addWidget(bottomBar)
        contentLayout.addWidget(tableFrame)
        mainLayout.addWidget(contentWidget)

    # ==========================
    # LOGIC: LOAD DATA
    # ==========================
    def loadData(self, members):
        self.table.setRowCount(0)
        if not members:
            self.lblEmpty.show()
            self.table.hide()
            self.lblTotal.setText("Total Members: 0")
            return

        self.lblEmpty.hide()
        self.table.show()
        self.lblTotal.setText(f"Total Members: {len(members)}")

        for row, m in enumerate(members):
            self.table.insertRow(row)
            self.table.setRowHeight(row, 70)

            # 1. ID (Normal Text: 1, 2, 3)
            # Kita hapus widget kotak, ganti dengan QTableWidgetItem biasa
            idItem = QTableWidgetItem(str(m.id))
            idItem.setTextAlignment(Qt.AlignCenter)
            # idItem.setFont(QFont("Segoe UI", 10, QFont.Bold)) # Optional: jika ingin bold
            self.table.setItem(row, 0, idItem)

            # 2. Name
            nameItem = QTableWidgetItem(m.name)
            nameItem.setFont(QFont("Segoe UI", 10, QFont.Bold))
            self.table.setItem(row, 1, nameItem)

            # 3. Phone
            phoneItem = QTableWidgetItem(m.phoneNumber)
            self.table.setItem(row, 2, phoneItem)

            # 4. Points (Colored Badge)
            self.table.setCellWidget(row, 3, self._createPointBadge(m.point))

            # 5. Actions
            self.table.setCellWidget(row, 4, self._createActionButtons(m.id))

    # --- CUSTOM WIDGETS ---
    
    # (Method _createIdBadge SUDAH DIHAPUS karena tidak dipakai lagi)

    def _createPointBadge(self, points):
        w = QWidget()
        l = QHBoxLayout(w)
        l.setContentsMargins(0,0,0,0)
        
        # Logic Warna Poin
        if points < 50:
            bg, fg = "#FEF3C7", "#B45309" # Kuning (Bronze)
        elif points < 200:
            bg, fg = "#DBEAFE", "#1E40AF" # Biru (Silver)
        else:
            bg, fg = "#D1FAE5", "#065F46" # Hijau (Gold)
            
        lbl = QLabel(f"{points} pts")
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet(f"background-color: {bg}; color: {fg}; padding: 5px 12px; border-radius: 12px; font-weight: bold;")
        l.addWidget(lbl)
        return w

    def _createActionButtons(self, mid):
        w = QWidget()
        l = QHBoxLayout(w)
        l.setContentsMargins(0,0,0,0)
        l.setSpacing(8)
        
        btnEdit = QPushButton("✏️")
        btnEdit.setFixedSize(30,30)
        btnEdit.setCursor(Qt.PointingHandCursor)
        btnEdit.setStyleSheet(f"background: transparent; color: {COLOR_PRIMARY}; border-radius: 5px;")
        btnEdit.clicked.connect(lambda: self.editMember(mid))
        
        btnDel = QPushButton("🗑️")
        btnDel.setFixedSize(30,30)
        btnDel.setCursor(Qt.PointingHandCursor)
        btnDel.setStyleSheet("background: transparent; color: #DC2626; border-radius: 5px;")
        btnDel.clicked.connect(lambda: self.deleteMember(mid))
        
        l.addWidget(btnEdit)
        l.addWidget(btnDel)
        return w

class MemberFormDialog(QDialog):
    def __init__(self, parent=None, member_data=None):
        super().__init__(parent)
        self.setWindowTitle("Member Form")
        self.setFixedWidth(400)
        self.setStyleSheet(f"background-color: white;")
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20,20,20,20)
        
        title = QLabel("Edit Member" if member_data else "Add New Member")
        title.setStyleSheet(f"color: {COLOR_PRIMARY}; font-size: 20px; font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(title)
        
        # Form Inputs
        self.inpName = QLineEdit()
        self.inpName.setPlaceholderText("Full Name")
        self.inpName.setStyleSheet(f"border: 1px solid {COLOR_BORDER}; border-radius: 8px; padding: 8px;")
        
        self.inpPhone = QLineEdit()
        self.inpPhone.setPlaceholderText("Phone Number (e.g. 0812...)")
        self.inpPhone.setStyleSheet(f"border: 1px solid {COLOR_BORDER}; border-radius: 8px; padding: 8px;")
        
        self.inpPoints = QSpinBox()
        self.inpPoints.setRange(0, 100000)
        self.inpPoints.setStyleSheet(f"border: 1px solid {COLOR_BORDER}; border-radius: 8px; padding: 8px;")
        
        form = QFormLayout()
        form.addRow("Name:", self.inpName)
        form.addRow("Phone:", self.inpPhone)
        form.addRow("Points:", self.inpPoints)
        layout.addLayout(form)
        
        # Buttons
        btnBox = QHBoxLayout()
        btnCancel = QPushButton("Cancel")
        btnCancel.setStyleSheet("border: 1px solid #ccc; border-radius: 8px; padding: 8px;")
        btnCancel.clicked.connect(self.reject)
        
        btnSave = QPushButton("Save Member")
        btnSave.setStyleSheet(f"background-color: {COLOR_PRIMARY}; color: white; border-radius: 8px; padding: 8px; font-weight: bold;")
        btnSave.clicked.connect(self.accept)
        
        btnBox.addWidget(btnCancel)
        btnBox.addWidget(btnSave)
        layout.addLayout(btnBox)

        # Populate Data if Edit
        if member_data:
            self.inpName.setText(member_data.name)
            self.inpPhone.setText(member_data.phoneNumber)
            self.inpPoints.setValue(member_data.point)

    def getData(self):
        return {
            "name": self.inpName.text(),
            "phoneNumber": self.inpPhone.text(),
            "point": self.inpPoints.value()
        }