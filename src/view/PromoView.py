import os
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QDialog, QFormLayout, QLineEdit, 
                             QComboBox, QDateEdit, QCheckBox, QStackedWidget, 
                             QFrame, QAbstractItemView, QGraphicsDropShadowEffect, 
                             QSizePolicy)
from PyQt5.QtCore import Qt, QDate, QSize, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QColor, QFont, QIcon, QPixmap

# --- KONFIGURASI WARNA ---
COLORS = {
    "primary": "#006C3F",       # Hijau Cashync
    "primary_hover": "#005a34",
    "secondary": "#F2CA1E",     # Kuning Aksen
    "bg_app": "#F4F4F5",        # Abu muda
    "bg_white": "#FFFFFF",      # Putih
    "text_dark": "#2B2B2B",     
    "text_white": "#FFFFFF",
    "text_muted": "#71717A",    
    "border": "#E4E4E7",        
    "danger": "#EF4444",
    "danger_bg": "#FEF2F2"
}

# --- GLOBAL STYLESHEET ---
STYLESHEET = f"""
    QWidget {{
        font-family: 'Segoe UI', sans-serif;
        color: {COLORS['text_dark']};
        font-size: 14px;
    }}
    
    /* HEADER STYLE */
    #HeaderFrame {{
        background-color: {COLORS['bg_white']};
        border-bottom: 1px solid {COLORS['border']};
    }}
    
    /* SIDEBAR STYLE */
    #SidebarFrame {{
        background-color: {COLORS['primary']};
        border: none;
    }}
    #SidebarFrame QLabel {{
        background-color: transparent;
        color: white;
    }}
    
    /* BUTTONS UMUM */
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
    
    /* HEADER TABEL */
    QHeaderView::section {{
        background-color: {COLORS['primary']};
        color: white;
        padding: 12px 10px;
        border: none;
        border-right: 1px solid {COLORS['primary_hover']};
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
        self.sidebar_expanded = False 
        self.setup_ui()

    def setup_ui(self):
        # Layout Paling Luar
        outer_layout = QHBoxLayout(self)
        outer_layout.setContentsMargins(0, 0, 0, 0)
        outer_layout.setSpacing(0)

        # ==================================================
        # 1. SIDEBAR (KIRI)
        # ==================================================
        self.sidebar = QFrame()
        self.sidebar.setObjectName("SidebarFrame")
        self.sidebar.setFixedWidth(0) # Default Tertutup
        self.sidebar.setFrameShape(QFrame.NoFrame)
        
        # [FIX] Baris penyebab error dihapus.
        # CSS 'background-color: transparent' pada tombol sudah cukup mencegah glitch.
        
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(0, 20, 0, 20)
        sidebar_layout.setSpacing(5)

        # Label Menu
        lbl_menu = QLabel("  MAIN MENU")
        lbl_menu.setStyleSheet("color: rgba(255,255,255,0.6); font-weight: bold; font-size: 12px; margin-left: 10px; margin-bottom: 5px;")
        sidebar_layout.addWidget(lbl_menu)

        # Item Menu
        self.add_sidebar_btn(sidebar_layout, "Home")
        self.add_sidebar_btn(sidebar_layout, "Employee Management")
        self.add_sidebar_btn(sidebar_layout, "Product & Price")
        self.add_sidebar_btn(sidebar_layout, "Inventory")
        
        # Menu Aktif
        self.add_sidebar_btn(sidebar_layout, "Promotion Management", active=True)
        
        self.add_sidebar_btn(sidebar_layout, "Report")
        self.add_sidebar_btn(sidebar_layout, "Settings")

        sidebar_layout.addStretch()
        
        lbl_ver = QLabel("  v1.0.0")
        lbl_ver.setStyleSheet("color: rgba(255,255,255,0.4); font-size: 11px; margin-left: 10px;")
        sidebar_layout.addWidget(lbl_ver)

        outer_layout.addWidget(self.sidebar)

        # ==================================================
        # 2. KONTEN KANAN
        # ==================================================
        right_container = QWidget()
        right_layout = QVBoxLayout(right_container)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)

        # --- A. HEADER ---
        header_frame = QFrame()
        header_frame.setObjectName("HeaderFrame")
        header_frame.setFixedHeight(70)
        
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(20, 0, 30, 0)
        
        # Tombol Hamburger
        self.btn_menu = QPushButton("☰")
        self.btn_menu.setCursor(Qt.PointingHandCursor)
        self.btn_menu.setFixedSize(45, 45)
        self.btn_menu.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {COLORS['primary']};
                font-size: 26px;
                border: none;
                outline: none; 
            }}
            QPushButton:hover {{ background-color: {COLORS['bg_app']}; border-radius: 8px; }}
        """)
        self.btn_menu.clicked.connect(self.toggle_sidebar)

        # Logo
        lbl_logo = QLabel()
        current_dir = os.path.dirname(os.path.abspath(__file__))
        logo_path = os.path.join(current_dir, "../assets/logo.png")
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            lbl_logo.setPixmap(pixmap.scaledToHeight(35, Qt.SmoothTransformation))
        else:
            lbl_logo.setText("Cashync.")
            lbl_logo.setStyleSheet(f"color: {COLORS['primary']}; font-size: 24px; font-weight: 900;")

        # Admin Profile
        user_box = QWidget()
        u_lay = QHBoxLayout(user_box)
        u_lay.setContentsMargins(0,0,0,0)
        lbl_adm = QLabel("Admin 👤")
        lbl_adm.setStyleSheet(f"color: {COLORS['text_dark']}; font-weight: 600; font-size: 14px; background: transparent;")
        u_lay.addWidget(lbl_adm)

        header_layout.addWidget(self.btn_menu)
        header_layout.addWidget(lbl_logo)
        header_layout.addStretch()
        header_layout.addWidget(user_box)

        right_layout.addWidget(header_frame)

        # --- B. ISI KONTEN ---
        content_area = QWidget()
        content_area.setStyleSheet(f"background-color: {COLORS['bg_app']};")
        content_layout = QVBoxLayout(content_area)
        content_layout.setContentsMargins(40, 30, 40, 30)
        content_layout.setSpacing(20)

        # Sub Header
        page_header = QHBoxLayout()
        lbl_title = QLabel("Manajemen Promo")
        lbl_title.setStyleSheet("font-size: 24px; font-weight: 800; color: #2B2B2B;")
        
        self.btn_add = QPushButton("+ Buat Promo Baru")
        self.btn_add.setCursor(Qt.PointingHandCursor)
        self.btn_add.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['primary']}; color: white; border: none;
                padding: 10px 20px; font-size: 14px;
            }}
            QPushButton:hover {{ background-color: {COLORS['primary_hover']}; }}
        """)
        shadow_btn = QGraphicsDropShadowEffect()
        shadow_btn.setBlurRadius(15); shadow_btn.setColor(QColor(0, 108, 63, 80)); shadow_btn.setOffset(0, 4)
        self.btn_add.setGraphicsEffect(shadow_btn)

        page_header.addWidget(lbl_title)
        page_header.addStretch()
        page_header.addWidget(self.btn_add)
        content_layout.addLayout(page_header)

        # Card Tabel
        card = QFrame()
        card.setStyleSheet(f"QFrame {{ background-color: {COLORS['bg_white']}; border: 1px solid {COLORS['border']}; border-radius: 12px; }}")
        shadow_card = QGraphicsDropShadowEffect()
        shadow_card.setBlurRadius(20); shadow_card.setColor(QColor(0, 0, 0, 15)); shadow_card.setOffset(0, 2)
        card.setGraphicsEffect(shadow_card)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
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
        self.table.setStyleSheet("border-top-left-radius: 12px; border-top-right-radius: 12px;")

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(5, QHeaderView.Stretch)
        self.table.setColumnWidth(0, 50); self.table.setColumnWidth(2, 100); self.table.setColumnWidth(3, 180); self.table.setColumnWidth(4, 80)

        card_layout.addWidget(self.table)

        # Action Bar
        action_bar = QHBoxLayout()
        action_bar.setContentsMargins(20, 15, 20, 20)
        btn_style = f"QPushButton {{ background-color: white; border: 1px solid {COLORS['border']}; color: {COLORS['text_dark']}; padding: 6px 14px; outline: none; }}"
        
        self.btn_refresh = QPushButton("⟳ Refresh"); self.btn_refresh.setStyleSheet(btn_style)
        self.btn_edit = QPushButton("✏️ Edit Promo"); self.btn_edit.setStyleSheet(btn_style)
        self.btn_delete = QPushButton("🗑️ Hapus"); self.btn_delete.setStyleSheet(f"QPushButton {{ background-color: white; border: 1px solid #FCA5A5; color: {COLORS['danger']}; padding: 6px 14px; outline: none; }}")

        action_bar.addWidget(self.btn_refresh)
        action_bar.addStretch()
        action_bar.addWidget(self.btn_edit)
        action_bar.addWidget(self.btn_delete)
        
        card_layout.addLayout(action_bar)
        content_layout.addWidget(card)
        
        right_layout.addWidget(content_area)
        outer_layout.addWidget(right_container)

    # --- LOGIKA SIDEBAR ---
    def add_sidebar_btn(self, layout, text, active=False):
        btn = QPushButton(f"  {text}")
        btn.setCursor(Qt.PointingHandCursor)
        
        # Style khusus agar tombol transparan dan tidak ada kotak putih
        base_style = """
            QPushButton {
                text-align: left;
                padding: 12px 20px;
                border: none;
                outline: none;
                font-size: 14px;
                border-left: 4px solid transparent;
                background-color: transparent; 
            }
        """
        if active:
            style = base_style + f"""
                QPushButton {{
                    background-color: {COLORS['primary_hover']};
                    color: white;
                    border-left: 4px solid {COLORS['secondary']};
                    font-weight: bold;
                }}
            """
        else:
            style = base_style + f"""
                QPushButton {{
                    color: rgba(255,255,255,0.8);
                }}
                QPushButton:hover {{
                    background-color: {COLORS['primary_hover']};
                    color: white;
                }}
            """
        
        btn.setStyleSheet(style)
        layout.addWidget(btn)
        return btn

    def toggle_sidebar(self):
        width = self.sidebar.width()
        
        if width == 0:
            new_width = 250
            self.sidebar_expanded = True
        else:
            new_width = 0
            self.sidebar_expanded = False

        self.anim = QPropertyAnimation(self.sidebar, b"minimumWidth")
        self.anim.setDuration(300)
        self.anim.setStartValue(width)
        self.anim.setEndValue(new_width)
        self.anim.setEasingCurve(QEasingCurve.InOutQuart)
        self.anim.start()
        
        self.anim_max = QPropertyAnimation(self.sidebar, b"maximumWidth")
        self.anim_max.setDuration(300)
        self.anim_max.setStartValue(width)
        self.anim_max.setEndValue(new_width)
        self.anim_max.setEasingCurve(QEasingCurve.InOutQuart)
        self.anim_max.start()

    # --- HELPER DATA ---
    def set_table_data(self, rows):
        self.table.setRowCount(0)
        for row_idx, row_data in enumerate(rows):
            self.table.insertRow(row_idx)
            self.table.setRowHeight(row_idx, 55)
            for col_idx, data in enumerate(row_data):
                item = QTableWidgetItem(str(data))
                if col_idx in [0, 2, 3, 4]: item.setTextAlignment(Qt.AlignCenter)
                else: item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                if col_idx == 4:
                    if str(data) == "Aktif":
                        item.setForeground(QColor(COLORS['primary']))
                        font = item.font(); font.setBold(True); item.setFont(font)
                    else:
                        item.setForeground(QColor(COLORS['text_muted']))
                self.table.setItem(row_idx, col_idx, item)

    def get_selected_id(self):
        curr = self.table.currentRow()
        if curr >= 0: return int(self.table.item(curr, 0).text())
        return None


# ============================================================
# POPUP FORM (Sama seperti sebelumnya)
# ============================================================
class PromoForm(QDialog):
    def __init__(self, parent=None, title="Form Promo"):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.resize(500, 650)
        self.setStyleSheet(STYLESHEET + f"QDialog {{ background-color: white; }}")
        self.setup_form()

    def setup_form(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30); layout.setSpacing(15)

        lbl = QLabel(self.windowTitle())
        lbl.setStyleSheet(f"font-size: 20px; font-weight: 800; color: {COLORS['primary']};")
        layout.addWidget(lbl)

        form = QFormLayout()
        form.setVerticalSpacing(15); form.setHorizontalSpacing(20)

        self.inp_id = QLineEdit(); self.inp_id.setPlaceholderText("(Auto)"); self.inp_id.setReadOnly(True)
        self.inp_id.setStyleSheet("background-color: #F4F4F5; color: #AAA;")
        form.addRow("ID Promo", self.inp_id)

        self.inp_name = QLineEdit(); self.inp_name.setPlaceholderText("Nama promo...")
        form.addRow("Nama", self.inp_name)

        self.inp_type = QComboBox(); self.inp_type.addItems(["- Pilih -", "DISCOUNT", "buyXGetY"])
        form.addRow("Tipe", self.inp_type)

        d_lay = QHBoxLayout()
        self.inp_start = QDateEdit(); self.inp_start.setDisplayFormat("yyyy-MM-dd"); self.inp_start.setDate(QDate.currentDate()); self.inp_start.setCalendarPopup(True)
        self.inp_end = QDateEdit(); self.inp_end.setDisplayFormat("yyyy-MM-dd"); self.inp_end.setDate(QDate.currentDate().addDays(30)); self.inp_end.setCalendarPopup(True)
        d_lay.addWidget(self.inp_start); d_lay.addWidget(QLabel("-")); d_lay.addWidget(self.inp_end)
        form.addRow("Periode", d_lay)

        self.chk_active = QCheckBox("Aktif"); self.chk_active.setChecked(True)
        self.chk_active.setStyleSheet(f"QCheckBox::indicator:checked {{ background-color: {COLORS['primary']}; border-color: {COLORS['primary']}; }}")
        form.addRow("", self.chk_active)

        layout.addLayout(form)

        self.dyn_frame = QFrame()
        self.dyn_frame.setStyleSheet(f"background-color: {COLORS['bg_app']}; border-radius: 8px; padding: 10px;")
        d_l = QVBoxLayout(self.dyn_frame)
        self.stack = QStackedWidget(); d_l.addWidget(self.stack); layout.addWidget(self.dyn_frame)

        self.stack.addWidget(QWidget())
        
        p1 = QWidget(); f1 = QFormLayout(p1)
        self.inp_disc_type = QComboBox(); self.inp_disc_type.addItems(["PERCENT", "FIXED"])
        self.inp_disc_val = QLineEdit(); self.inp_target = QLineEdit(); self.inp_target.setPlaceholderText("0 (Semua)")
        f1.addRow("Jenis", self.inp_disc_type); f1.addRow("Nilai", self.inp_disc_val); f1.addRow("Target ID", self.inp_target)
        self.stack.addWidget(p1)

        p2 = QWidget(); f2 = QFormLayout(p2)
        self.inp_buy_q = QLineEdit(); self.inp_buy_id = QLineEdit()
        self.inp_free_q = QLineEdit(); self.inp_free_id = QLineEdit()
        f2.addRow("Beli Qty", self.inp_buy_q); f2.addRow("Prod ID (Beli)", self.inp_buy_id)
        f2.addRow("Gratis Qty", self.inp_free_q); f2.addRow("Prod ID (Gratis)", self.inp_free_id)
        self.stack.addWidget(p2)

        layout.addStretch()

        b_lay = QHBoxLayout()
        self.btn_cncl = QPushButton("Batal"); self.btn_cncl.setCursor(Qt.PointingHandCursor)
        self.btn_cncl.setStyleSheet(f"border: 1px solid {COLORS['border']}; background: white;")
        self.btn_sav = QPushButton("Simpan Data"); self.btn_sav.setCursor(Qt.PointingHandCursor)
        self.btn_sav.setStyleSheet(f"border: none; background: {COLORS['primary']}; color: white;")
        b_lay.addWidget(self.btn_cncl); b_lay.addWidget(self.btn_sav)
        layout.addLayout(b_lay)

        self.inp_type.currentTextChanged.connect(self.on_change)
        self.btn_cncl.clicked.connect(self.reject); self.btn_sav.clicked.connect(self.accept)

    def on_change(self, t):
        if t == "DISCOUNT": self.stack.setCurrentIndex(1)
        elif t == "buyXGetY": self.stack.setCurrentIndex(2)
        else: self.stack.setCurrentIndex(0)

    def get_data(self):
        d = {
            "id": self.inp_id.text(), "name": self.inp_name.text(), "type": self.inp_type.currentText(),
            "start": self.inp_start.date().toString("yyyy-MM-dd"), "end": self.inp_end.date().toString("yyyy-MM-dd"),
            "active": 1 if self.chk_active.isChecked() else 0,
            "disc_type": None, "disc_val": 0, "target_pid": 0, "buy_qty": 0, "free_qty": 0, "buy_pid": 0, "free_pid": 0
        }
        if d["type"] == "DISCOUNT":
            d["disc_type"] = self.inp_disc_type.currentText()
            try: d["disc_val"] = float(self.inp_disc_val.text())
            except: pass
            try: d["target_pid"] = int(self.inp_target.text())
            except: pass
        elif d["type"] == "buyXGetY":
            try: d["buy_qty"] = int(self.inp_buy_q.text())
            except: pass
            try: d["free_qty"] = int(self.inp_free_q.text())
            except: pass
            try: d["buy_pid"] = int(self.inp_buy_id.text())
            except: pass
            try: d["free_pid"] = int(self.inp_free_id.text())
            except: pass
        return d