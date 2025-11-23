import os
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QDialog, QFormLayout, QLineEdit, 
                             QComboBox, QDateEdit, QCheckBox, QStackedWidget, 
                             QFrame, QAbstractItemView, QGraphicsDropShadowEffect)
from PyQt5.QtCore import Qt, QDate, QSize
from PyQt5.QtGui import QColor, QFont, QIcon, QPixmap

# --- PALET WARNA ---
COLORS = {
    "primary": "#006C3F",       # Hijau Cashync
    "primary_hover": "#005a34",
    "bg_app": "#F4F4F5",        
    "bg_white": "#FFFFFF",      
    "text_dark": "#2B2B2B",     
    "text_muted": "#71717A",    
    "border": "#E4E4E7",        
    "danger": "#EF4444",
    "danger_bg": "#FEF2F2"
}

# Global Style QSS
STYLESHEET = f"""
    QWidget {{
        font-family: 'Segoe UI', sans-serif;
        color: {COLORS['text_dark']};
        font-size: 14px;
    }}
    
    /* HEADER ATAS (CASYNC) */
    #HeaderFrame {{
        background-color: {COLORS['bg_white']};
        border-bottom: 1px solid {COLORS['border']};
    }}
    #HeaderFrame QLabel {{
        background-color: transparent; 
    }}
    
    /* BUTTONS */
    QPushButton {{
        border-radius: 8px;
        padding: 8px 16px;
        font-weight: 600;
    }}
    
    /* INPUTS */
    QLineEdit, QComboBox, QDateEdit {{
        border: 1px solid {COLORS['border']};
        border-radius: 6px;
        padding: 8px 10px;
        background-color: white;
        selection-background-color: {COLORS['primary']};
    }}
    QLineEdit:focus, QComboBox:focus {{
        border: 1px solid {COLORS['primary']};
    }}

    /* TABLE */
    QTableWidget {{
        background-color: white;
        border: none;
        gridline-color: #F4F4F5;
    }}
    
    /* --- REVISI: HEADER TABEL HIJAU --- */
    QHeaderView::section {{
        background-color: {COLORS['primary']};  /* Warna Hijau */
        color: white;                           /* Teks Putih */
        padding: 12px 10px;
        border: none;
        border-right: 1px solid {COLORS['primary_hover']}; /* Garis pemisah halus */
        font-weight: bold;
        font-size: 13px;
        text-transform: uppercase;
        text-align: left;
    }}
    
    QTableWidget::item {{
        padding: 5px;
        border-bottom: 1px solid #F4F4F5;
        color: {COLORS['text_dark']};
    }}
    QTableWidget::item:selected {{
        background-color: #E6F0EB;
        color: {COLORS['primary']};
    }}
"""

class PromoView(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(STYLESHEET)
        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ==================================================
        # 1. HEADER (White & Clean)
        # ==================================================
        header_frame = QFrame()
        header_frame.setObjectName("HeaderFrame")
        header_frame.setFixedHeight(70)
        
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(30, 0, 30, 0)
        
        # LOGO
        lbl_logo = QLabel()
        current_dir = os.path.dirname(os.path.abspath(__file__))
        logo_path = os.path.join(current_dir, "../assets/logo.png")
        
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            scaled_pixmap = pixmap.scaledToHeight(40, Qt.SmoothTransformation)
            lbl_logo.setPixmap(scaled_pixmap)
        else:
            lbl_logo.setText("Cashync.")
            lbl_logo.setStyleSheet(f"color: {COLORS['primary']}; font-size: 26px; font-weight: 900;")
        
        # USER PROFILE
        user_container = QWidget()
        user_layout = QHBoxLayout(user_container)
        user_layout.setContentsMargins(0,0,0,0)
        
        lbl_icon = QLabel("👤") 
        lbl_icon.setStyleSheet("font-size: 18px; margin-right: 5px; background: transparent;")
        lbl_user = QLabel("Admin")
        lbl_user.setStyleSheet(f"color: {COLORS['text_dark']}; font-weight: 600; font-size: 14px; background: transparent;")
        
        user_layout.addWidget(lbl_icon)
        user_layout.addWidget(lbl_user)
        
        header_layout.addWidget(lbl_logo)
        header_layout.addStretch()
        header_layout.addWidget(user_container)
        
        main_layout.addWidget(header_frame)

        # ==================================================
        # 2. KONTEN UTAMA
        # ==================================================
        content_area = QWidget()
        content_area.setStyleSheet(f"background-color: {COLORS['bg_app']};")
        content_layout = QVBoxLayout(content_area)
        content_layout.setContentsMargins(40, 30, 40, 30)
        content_layout.setSpacing(20)

        # Sub-Header
        page_header = QHBoxLayout()
        lbl_title = QLabel("Manajemen Promo")
        lbl_title.setStyleSheet("font-size: 24px; font-weight: 800; color: #2B2B2B;")
        
        self.btn_add = QPushButton("+ Buat Promo Baru")
        self.btn_add.setCursor(Qt.PointingHandCursor)
        self.btn_add.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['primary']}; 
                color: white; 
                border: none;
                font-size: 14px;
                padding: 10px 20px;
                border-radius: 8px;
            }}
            QPushButton:hover {{ background-color: {COLORS['primary_hover']}; }}
        """)
        
        # Shadow effect for button
        shadow_btn = QGraphicsDropShadowEffect()
        shadow_btn.setBlurRadius(15)
        shadow_btn.setColor(QColor(0, 108, 63, 80))
        shadow_btn.setOffset(0, 4)
        self.btn_add.setGraphicsEffect(shadow_btn)

        page_header.addWidget(lbl_title)
        page_header.addStretch()
        page_header.addWidget(self.btn_add)
        
        content_layout.addLayout(page_header)

        # Card Container
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['bg_white']};
                border: 1px solid {COLORS['border']};
                border-radius: 12px;
            }}
        """)
        shadow_card = QGraphicsDropShadowEffect()
        shadow_card.setBlurRadius(20)
        shadow_card.setColor(QColor(0, 0, 0, 15))
        shadow_card.setOffset(0, 2)
        card.setGraphicsEffect(shadow_card)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0) # Reset margin biar header tabel mepet atas
        card_layout.setSpacing(0)

        # Tabel
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "NAMA PROMO", "TIPE", "PERIODE", "STATUS", "DETAIL"])
        self.table.verticalHeader().setVisible(False)
        self.table.setFrameShape(QFrame.NoFrame)
        self.table.setFocusPolicy(Qt.NoFocus)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setShowGrid(False)

        # Margin di atas tabel sedikit agar header hijau tidak tertutup radius card
        self.table.setStyleSheet("border-top-left-radius: 12px; border-top-right-radius: 12px;")

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch) 
        header.setSectionResizeMode(5, QHeaderView.Stretch)
        self.table.setColumnWidth(0, 50)
        self.table.setColumnWidth(2, 100)
        self.table.setColumnWidth(3, 180)
        self.table.setColumnWidth(4, 80)

        card_layout.addWidget(self.table)

        # Action Bar
        action_bar = QHBoxLayout()
        action_bar.setContentsMargins(20, 15, 20, 20)
        
        btn_secondary_style = f"""
            QPushButton {{
                background-color: white;
                border: 1px solid {COLORS['border']};
                color: {COLORS['text_dark']};
                padding: 6px 14px;
                font-size: 13px;
            }}
            QPushButton:hover {{ background-color: {COLORS['bg_app']}; border-color: #D4D4D8; }}
        """
        
        self.btn_refresh = QPushButton("⟳ Refresh")
        self.btn_refresh.setCursor(Qt.PointingHandCursor)
        self.btn_refresh.setStyleSheet(btn_secondary_style)
        
        self.btn_edit = QPushButton("✏️ Edit Promo")
        self.btn_edit.setCursor(Qt.PointingHandCursor)
        self.btn_edit.setStyleSheet(btn_secondary_style)
        
        self.btn_delete = QPushButton("🗑️ Hapus")
        self.btn_delete.setCursor(Qt.PointingHandCursor)
        self.btn_delete.setStyleSheet(f"""
            QPushButton {{
                background-color: white;
                border: 1px solid #FCA5A5;
                color: {COLORS['danger']};
                padding: 6px 14px;
                font-size: 13px;
            }}
            QPushButton:hover {{ background-color: {COLORS['danger_bg']}; }}
        """)

        action_bar.addWidget(self.btn_refresh)
        action_bar.addStretch()
        action_bar.addWidget(self.btn_edit)
        action_bar.addWidget(self.btn_delete)
        
        card_layout.addLayout(action_bar)

        content_layout.addWidget(card)
        main_layout.addWidget(content_area)

    def set_table_data(self, rows):
        self.table.setRowCount(0)
        for row_idx, row_data in enumerate(rows):
            self.table.insertRow(row_idx)
            self.table.setRowHeight(row_idx, 55)
            for col_idx, data in enumerate(row_data):
                item = QTableWidgetItem(str(data))
                if col_idx in [0, 2, 3, 4]:
                    item.setTextAlignment(Qt.AlignCenter)
                else:
                    item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                
                if col_idx == 4: # Status
                    if str(data) == "Aktif":
                        item.setForeground(QColor(COLORS['primary']))
                        font = item.font()
                        font.setBold(True)
                        item.setFont(font)
                    else:
                        item.setForeground(QColor(COLORS['text_muted']))

                self.table.setItem(row_idx, col_idx, item)

    def get_selected_id(self):
        curr = self.table.currentRow()
        if curr >= 0:
            return int(self.table.item(curr, 0).text())
        return None


# ============================================================
# FORM POPUP (Style Tetap Sama)
# ============================================================
class PromoForm(QDialog):
    def __init__(self, parent=None, title="Form Promo"):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.resize(500, 650)
        self.setStyleSheet(STYLESHEET + f"""
            QDialog {{ background-color: white; }}
            QLabel {{ font-weight: 600; color: {COLORS['text_dark']}; background: transparent; }}
        """)
        self.setup_form()

    def setup_form(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        lbl_title = QLabel(self.windowTitle())
        lbl_title.setStyleSheet(f"font-size: 20px; color: {COLORS['primary']}; font-weight: 800;")
        layout.addWidget(lbl_title)

        form_layout = QFormLayout()
        form_layout.setVerticalSpacing(15)
        form_layout.setHorizontalSpacing(20)

        self.inp_id = QLineEdit()
        self.inp_id.setPlaceholderText("(Auto)")
        self.inp_id.setReadOnly(True)
        self.inp_id.setStyleSheet("background-color: #F4F4F5; color: #A1A1AA;")
        form_layout.addRow("ID Promo", self.inp_id)

        self.inp_name = QLineEdit()
        self.inp_name.setPlaceholderText("Nama Promo...")
        form_layout.addRow("Nama", self.inp_name)

        self.inp_type = QComboBox()
        self.inp_type.addItems(["- Pilih Tipe -", "DISCOUNT", "buyXGetY"])
        form_layout.addRow("Tipe", self.inp_type)

        d_layout = QHBoxLayout()
        self.inp_start = QDateEdit()
        self.inp_start.setDisplayFormat("yyyy-MM-dd")
        self.inp_start.setDate(QDate.currentDate())
        self.inp_start.setCalendarPopup(True)
        self.inp_end = QDateEdit()
        self.inp_end.setDisplayFormat("yyyy-MM-dd")
        self.inp_end.setDate(QDate.currentDate().addDays(30))
        self.inp_end.setCalendarPopup(True)
        d_layout.addWidget(self.inp_start)
        d_layout.addWidget(QLabel("-"))
        d_layout.addWidget(self.inp_end)
        form_layout.addRow("Periode", d_layout)

        self.chk_active = QCheckBox("Aktif")
        self.chk_active.setChecked(True)
        self.chk_active.setStyleSheet(f"QCheckBox::indicator:checked {{ background-color: {COLORS['primary']}; border-color: {COLORS['primary']}; }}")
        form_layout.addRow("", self.chk_active)

        layout.addLayout(form_layout)

        self.dynamic_frame = QFrame()
        self.dynamic_frame.setStyleSheet(f"background-color: {COLORS['bg_app']}; border-radius: 8px; padding: 10px;")
        dyn_layout = QVBoxLayout(self.dynamic_frame)
        self.stack = QStackedWidget()
        dyn_layout.addWidget(self.stack)
        layout.addWidget(self.dynamic_frame)

        self.stack.addWidget(QWidget())

        p_disc = QWidget()
        f_disc = QFormLayout(p_disc)
        self.inp_disc_type = QComboBox()
        self.inp_disc_type.addItems(["PERCENT", "FIXED"])
        self.inp_disc_val = QLineEdit()
        self.inp_target_pid = QLineEdit()
        self.inp_target_pid.setPlaceholderText("0 (Semua)")
        f_disc.addRow("Jenis", self.inp_disc_type)
        f_disc.addRow("Nilai", self.inp_disc_val)
        f_disc.addRow("Target ID", self.inp_target_pid)
        self.stack.addWidget(p_disc)

        p_bogo = QWidget()
        f_bogo = QFormLayout(p_bogo)
        self.inp_buy_qty = QLineEdit()
        self.inp_buy_pid = QLineEdit()
        self.inp_free_qty = QLineEdit()
        self.inp_free_pid = QLineEdit()
        f_bogo.addRow("Beli Qty", self.inp_buy_qty)
        f_bogo.addRow("Produk ID", self.inp_buy_pid)
        f_bogo.addRow("Gratis Qty", self.inp_free_qty)
        f_bogo.addRow("Produk ID", self.inp_free_pid)
        self.stack.addWidget(p_bogo)

        layout.addStretch()

        h_btn = QHBoxLayout()
        self.btn_cancel = QPushButton("Batal")
        self.btn_cancel.setCursor(Qt.PointingHandCursor)
        self.btn_cancel.setStyleSheet(f"border: 1px solid {COLORS['border']}; background: white; color: {COLORS['text_dark']};")
        self.btn_save = QPushButton("Simpan Data")
        self.btn_save.setCursor(Qt.PointingHandCursor)
        self.btn_save.setStyleSheet(f"border: none; background: {COLORS['primary']}; color: white;")
        h_btn.addWidget(self.btn_cancel)
        h_btn.addWidget(self.btn_save)
        layout.addLayout(h_btn)

        self.inp_type.currentTextChanged.connect(self.on_type_change)
        self.btn_cancel.clicked.connect(self.reject)
        self.btn_save.clicked.connect(self.accept)

    def on_type_change(self, text):
        if text == "DISCOUNT": self.stack.setCurrentIndex(1)
        elif text == "buyXGetY": self.stack.setCurrentIndex(2)
        else: self.stack.setCurrentIndex(0)

    def get_data(self):
        data = {
            "id": self.inp_id.text(),
            "name": self.inp_name.text(),
            "type": self.inp_type.currentText(),
            "start": self.inp_start.date().toString("yyyy-MM-dd"),
            "end": self.inp_end.date().toString("yyyy-MM-dd"),
            "active": 1 if self.chk_active.isChecked() else 0,
            "disc_type": None, "disc_val": 0, "target_pid": 0,
            "buy_qty": 0, "free_qty": 0, "buy_pid": 0, "free_pid": 0
        }
        if data["type"] == "DISCOUNT":
            data["disc_type"] = self.inp_disc_type.currentText()
            try: data["disc_val"] = float(self.inp_disc_val.text())
            except: pass
            try: data["target_pid"] = int(self.inp_target_pid.text())
            except: pass
        elif data["type"] == "buyXGetY":
            try: data["buy_qty"] = int(self.inp_buy_qty.text())
            except: pass
            try: data["free_qty"] = int(self.inp_free_qty.text())
            except: pass
            try: data["buy_pid"] = int(self.inp_buy_pid.text())
            except: pass
            try: data["free_pid"] = int(self.inp_free_pid.text())
            except: pass
        return data