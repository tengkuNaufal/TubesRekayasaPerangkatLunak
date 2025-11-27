import os
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QDialog, QFormLayout, QLineEdit, 
                             QComboBox, QDateEdit, QCheckBox, QStackedWidget, 
                             QFrame, QAbstractItemView, QCompleter)
from PyQt5.QtCore import Qt, QDate, QSize
from PyQt5.QtGui import QColor, QFont, QIcon, QCursor

# --- KONFIGURASI WARNA ---
COLORS = {
    "primary": "#0f5132",       
    "primary_hover": "#0a3622",
    "bg_app": "#fcf8f5",        
    "bg_white": "#FFFFFF",      
    "text_dark": "#2B2B2B",     
    "border": "#e0e0e0",        
    "danger": "#EF4444"
}

class PromoView(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Promotion Management")
        self.resize(1100, 700)
        self.setStyleSheet(f"background-color: {COLORS['bg_app']}; font-family: 'Segoe UI', sans-serif;")

        # --- MAIN LAYOUT ---
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- 1. NAVIGATION HEADER ---
        navFrame = QFrame()
        navFrame.setFixedHeight(70)
        navFrame.setStyleSheet(f"QFrame {{ background-color: white; border-bottom: 1px solid {COLORS['border']}; }}")
        
        navLayout = QHBoxLayout(navFrame)
        navLayout.setContentsMargins(30, 0, 30, 0)
        navLayout.setSpacing(20)

        # Tombol Back
        self.btnBack = QPushButton("←  Back to Dashboard")
        self.btnBack.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnBack.setStyleSheet(f"""
            QPushButton {{ 
                color: {COLORS['primary']}; 
                font-weight: bold; 
                font-size: 14px; 
                border: none; 
                background: transparent; 
                text-align: left; 
            }}
            QPushButton:hover {{ color: {COLORS['primary_hover']}; text-decoration: underline; }}
        """)
        self.btnBack.clicked.connect(self.close)

        separator = QFrame()
        separator.setFixedSize(1, 25)
        separator.setStyleSheet(f"background-color: {COLORS['border']};")

        navLayout.addWidget(self.btnBack)
        navLayout.addWidget(separator)
        navLayout.addStretch()
        main_layout.addWidget(navFrame)

        # --- 2. CONTENT CONTAINER ---
        contentWidget = QWidget()
        contentLayout = QVBoxLayout(contentWidget)
        contentLayout.setContentsMargins(30, 30, 30, 30)
        contentLayout.setSpacing(20)

        # --- PAGE HEADER ---
        page_header = QHBoxLayout()
        headerTextLayout = QVBoxLayout()
        lbl_title = QLabel("Promotion Management")
        lbl_title.setStyleSheet(f"font-size: 24px; font-weight: bold; color: {COLORS['primary']};")
        lbl_sub = QLabel("Create and manage discount campaigns")
        lbl_sub.setStyleSheet("font-size: 14px; color: #666; margin-top: 5px;")
        headerTextLayout.addWidget(lbl_title)
        headerTextLayout.addWidget(lbl_sub)
        
        self.btn_add = QPushButton("+ Buat Promo Baru")
        self.btn_add.setCursor(Qt.PointingHandCursor)
        self.btn_add.setStyleSheet(f"""
            QPushButton {{ background-color: {COLORS['primary']}; color: white; border: none; padding: 10px 20px; font-size: 14px; border-radius: 5px; font-weight: bold; }}
            QPushButton:hover {{ background-color: {COLORS['primary_hover']}; }}
        """)

        page_header.addLayout(headerTextLayout)
        page_header.addStretch()
        page_header.addWidget(self.btn_add)
        contentLayout.addLayout(page_header)

        # --- TABLE CARD ---
        card = QFrame()
        card.setStyleSheet(f"QFrame {{ background-color: {COLORS['bg_white']}; border: 1px solid {COLORS['border']}; border-radius: 5px; }}")
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0); card_layout.setSpacing(0)

        self.table = QTableWidget(); self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "NAMA PROMO", "TIPE", "PERIODE", "STATUS", "DETAIL"])
        self.table.verticalHeader().setVisible(False); self.table.setFrameShape(QFrame.NoFrame)
        self.table.setFocusPolicy(Qt.NoFocus); self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers); self.table.setShowGrid(False)
        self.table.setAlternatingRowColors(True)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch); header.setSectionResizeMode(5, QHeaderView.Stretch)
        header.setStyleSheet(f"QHeaderView::section {{ background-color: {COLORS['primary']}; color: white; padding: 12px; font-weight: bold; border: none; }}")
        
        self.table.setStyleSheet(f"""
            QTableWidget {{ background-color: white; border-radius: 5px; font-size: 14px; border: none; }}
            QTableWidget::item {{ padding-left: 10px; color: #333; border-bottom: 1px solid #f0f0f0; }}
            QTableWidget::item:selected {{ background-color: #eef5f0; color: {COLORS['primary']}; }}
        """)
        
        self.table.setColumnWidth(0, 50); self.table.setColumnWidth(2, 100); self.table.setColumnWidth(3, 180); self.table.setColumnWidth(4, 80)

        card_layout.addWidget(self.table)

        # ACTION BAR
        action_bar = QHBoxLayout(); action_bar.setContentsMargins(20, 15, 20, 20)
        btn_sec_style = f"background-color: white; border: 1px solid {COLORS['border']}; color: {COLORS['text_dark']}; padding: 6px 14px; border-radius: 4px;"
        
        self.btn_refresh = QPushButton("⟳ Refresh"); self.btn_refresh.setCursor(Qt.PointingHandCursor); self.btn_refresh.setStyleSheet(btn_sec_style)
        self.btn_edit = QPushButton("✏️ Edit Promo"); self.btn_edit.setCursor(Qt.PointingHandCursor); self.btn_edit.setStyleSheet(btn_sec_style)
        self.btn_delete = QPushButton("🗑️ Hapus"); self.btn_delete.setCursor(Qt.PointingHandCursor)
        self.btn_delete.setStyleSheet(f"background-color: #fee2e2; border: none; color: #991b1b; padding: 6px 14px; border-radius: 4px; font-weight: bold;")

        action_bar.addWidget(self.btn_refresh); action_bar.addStretch(); action_bar.addWidget(self.btn_edit); action_bar.addWidget(self.btn_delete)
        card_layout.addLayout(action_bar)
        
        contentLayout.addWidget(card)
        main_layout.addWidget(contentWidget)

    def set_table_data(self, rows):
        self.table.setRowCount(0)
        for row_idx, row_data in enumerate(rows):
            self.table.insertRow(row_idx); self.table.setRowHeight(row_idx, 55)
            for col_idx, data in enumerate(row_data):
                item = QTableWidgetItem(str(data))
                if col_idx in [0, 2, 3, 4]: item.setTextAlignment(Qt.AlignCenter)
                else: item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                if col_idx == 4:
                    if str(data) == "Aktif": item.setForeground(QColor(COLORS['primary'])); font = item.font(); font.setBold(True); item.setFont(font)
                    else: item.setForeground(QColor("#999"))
                self.table.setItem(row_idx, col_idx, item)

    def get_selected_id(self):
        curr = self.table.currentRow()
        if curr >= 0: return int(self.table.item(curr, 0).text())
        return None

# ============================================================
# POPUP FORM (Updated UI & Searchable Dropdown)
# ============================================================
# ============================================================
# POPUP FORM (MODERN & CLEAN DESIGN)
# ============================================================
class PromoForm(QDialog):
    def __init__(self, parent=None, title="Form Promo"):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.resize(550, 720)
        # Menghilangkan tombol '?' di header window agar lebih bersih
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowContextHelpButtonHint)
        self.setup_ui()

    def setup_ui(self):
        # --- 1. GLOBAL STYLESHEET (MODERN LOOK) ---
        # Kunci modernisasi ada di sini: Border Radius, Padding, dan Warna Halus
        self.setStyleSheet(f"""
            QDialog {{
                background-color: white;
            }}
            QLabel {{
                font-family: 'Segoe UI', sans-serif;
                font-size: 14px;
                color: #374151; /* Gray-700 */
                font-weight: 600;
            }}
            /* Input Style: Melengkung (Radius 8px), Padding Lega, Border Halus */
            QLineEdit, QComboBox, QDateEdit {{
                border: 1px solid #d1d5db; /* Gray-300 */
                border-radius: 8px;        /* LENGKUNGAN */
                padding: 10px 15px;        /* SPACE DALAM TEXTBOX */
                background-color: #f9fafb; /* Gray-50 */
                font-size: 14px;
                color: #111827;
                selection-background-color: {COLORS['primary']};
            }}
            /* Efek saat diklik (Focus) */
            QLineEdit:focus, QComboBox:focus, QDateEdit:focus {{
                border: 2px solid {COLORS['primary']};
                background-color: white;
            }}
            /* Styling Dropdown Arrow agar tidak kotak kaku */
            QComboBox::drop-down {{
                border: none;
                padding-right: 15px;
            }}
            QComboBox::down-arrow {{
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #6b7280; /* Panah custom sederhana */
                margin-right: 5px;
            }}
            QDateEdit::drop-down {{
                border: none;
            }}
            /* Checkbox Modern */
            QCheckBox {{
                spacing: 8px;
                font-size: 14px;
                color: #374151;
            }}
            QCheckBox::indicator {{
                width: 18px; height: 18px;
                border-radius: 4px;
                border: 1px solid #d1d5db;
            }}
            QCheckBox::indicator:checked {{
                background-color: {COLORS['primary']};
                border: 1px solid {COLORS['primary']};
            }}
        """)

        # --- 2. LAYOUT UTAMA ---
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(25)

        # Header Title
        lbl_header = QLabel(self.windowTitle())
        lbl_header.setStyleSheet(f"font-size: 24px; font-weight: 800; color: {COLORS['primary']}; margin-bottom: 5px;")
        main_layout.addWidget(lbl_header)

        # Form Container
        form_layout = QFormLayout()
        form_layout.setVerticalSpacing(20)
        form_layout.setHorizontalSpacing(15)

        # --- FIELD INPUTS ---
        
        # ID (Read Only)
        self.inp_id = QLineEdit()
        self.inp_id.setPlaceholderText("Auto-generated ID")
        self.inp_id.setReadOnly(True)
        self.inp_id.setStyleSheet("background-color: #f3f4f6; color: #9ca3af; border: 1px solid #e5e7eb;")
        form_layout.addRow("ID Promo", self.inp_id)

        # Nama
        self.inp_name = QLineEdit()
        self.inp_name.setPlaceholderText("Contoh: Diskon Lebaran")
        form_layout.addRow("Nama Promo", self.inp_name)

        # Tipe
        self.inp_type = QComboBox()
        self.inp_type.addItems(["- Pilih Tipe -", "DISCOUNT", "buyXGetY"])
        self.inp_type.setCursor(Qt.PointingHandCursor)
        form_layout.addRow("Tipe Promo", self.inp_type)

        # Periode (Layout Horizontal)
        cont_date = QWidget()
        lay_date = QHBoxLayout(cont_date)
        lay_date.setContentsMargins(0,0,0,0); lay_date.setSpacing(10)

        self.inp_start = QDateEdit()
        self.inp_start.setDisplayFormat("yyyy-MM-dd"); self.inp_start.setDate(QDate.currentDate())
        self.inp_start.setCalendarPopup(True); self.inp_start.setCursor(Qt.PointingHandCursor)
        
        lbl_to = QLabel("s/d"); lbl_to.setStyleSheet("color: #6b7280; font-weight: normal;")
        
        self.inp_end = QDateEdit()
        self.inp_end.setDisplayFormat("yyyy-MM-dd"); self.inp_end.setDate(QDate.currentDate().addDays(30))
        self.inp_end.setCalendarPopup(True); self.inp_end.setCursor(Qt.PointingHandCursor)

        lay_date.addWidget(self.inp_start); lay_date.addWidget(lbl_to); lay_date.addWidget(self.inp_end)
        form_layout.addRow("Periode", cont_date)

        # Status Checkbox
        self.chk_active = QCheckBox("Status Aktif")
        self.chk_active.setChecked(True); self.chk_active.setCursor(Qt.PointingHandCursor)
        form_layout.addRow("", self.chk_active)

        main_layout.addLayout(form_layout)

        # Separator Line Halus
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet("background-color: #e5e7eb; margin: 10px 0;")
        main_layout.addWidget(sep)

        # --- DYNAMIC STACK (Isi form berubah sesuai tipe) ---
        self.stack = QStackedWidget()
        main_layout.addWidget(self.stack)

        # Helper untuk buat Searchable Combo dengan style sama
        def create_combo(placeholder):
            cb = QComboBox()
            cb.setEditable(True); cb.setInsertPolicy(QComboBox.NoInsert)
            cb.setPlaceholderText(placeholder)
            cb.completer().setCompletionMode(QCompleter.PopupCompletion)
            cb.completer().setFilterMode(Qt.MatchContains)
            return cb

        # PAGE 0: Kosong
        self.stack.addWidget(QWidget())

        # PAGE 1: DISCOUNT
        p1 = QWidget(); f1 = QFormLayout(p1); f1.setContentsMargins(0,10,0,0); f1.setVerticalSpacing(20)
        self.inp_disc_type = QComboBox(); self.inp_disc_type.addItems(["PERCENT", "FIXED"]); self.inp_disc_type.setCursor(Qt.PointingHandCursor)
        self.inp_disc_val = QLineEdit(); self.inp_disc_val.setPlaceholderText("Nominal (misal: 10 atau 5000)")
        self.inp_target_pid = create_combo("Cari produk...")
        
        f1.addRow("Jenis Potongan", self.inp_disc_type)
        f1.addRow("Nilai", self.inp_disc_val)
        f1.addRow("Target Produk", self.inp_target_pid)
        self.stack.addWidget(p1)

        # PAGE 2: BUY X GET Y
        p2 = QWidget(); f2 = QFormLayout(p2); f2.setContentsMargins(0,10,0,0); f2.setVerticalSpacing(15)
        
        # Sub-Labels
        lbl_buy = QLabel("SYARAT PEMBELIAN (X)"); lbl_buy.setStyleSheet(f"color:{COLORS['primary']}; margin-top:5px;")
        lbl_get = QLabel("HADIAH (Y)"); lbl_get.setStyleSheet(f"color:{COLORS['primary']}; margin-top:10px;")

        self.inp_buy_qty = QLineEdit(); self.inp_buy_qty.setPlaceholderText("Qty Beli")
        self.inp_buy_pid = create_combo("Cari produk beli...")
        self.inp_free_qty = QLineEdit(); self.inp_free_qty.setPlaceholderText("Qty Gratis")
        self.inp_free_pid = create_combo("Cari produk hadiah...")

        f2.addRow(lbl_buy)
        f2.addRow("Beli Qty", self.inp_buy_qty)
        f2.addRow("Produk", self.inp_buy_pid)
        f2.addRow(lbl_get)
        f2.addRow("Gratis Qty", self.inp_free_qty)
        f2.addRow("Produk", self.inp_free_pid)
        self.stack.addWidget(p2)

        main_layout.addStretch()

        # --- FOOTER BUTTONS ---
        btn_box = QHBoxLayout()
        btn_box.setSpacing(15)

        self.btn_cncl = QPushButton("Batal")
        self.btn_cncl.setCursor(Qt.PointingHandCursor); self.btn_cncl.setFixedHeight(45)
        self.btn_cncl.setStyleSheet(f"""
            QPushButton {{
                background-color: white; border: 1px solid #d1d5db; border-radius: 8px;
                color: #4b5563; font-weight: 600; font-size: 14px;
            }}
            QPushButton:hover {{ background-color: #f3f4f6; color: #111827; }}
        """)

        self.btn_sav = QPushButton("Simpan Promo")
        self.btn_sav.setCursor(Qt.PointingHandCursor); self.btn_sav.setFixedHeight(45)
        self.btn_sav.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['primary']}; border: none; border-radius: 8px;
                color: white; font-weight: 600; font-size: 14px;
            }}
            QPushButton:hover {{ background-color: {COLORS['primary_hover']}; }}
        """)

        btn_box.addWidget(self.btn_cncl)
        btn_box.addWidget(self.btn_sav)
        main_layout.addLayout(btn_box)

        # Connect Events
        self.inp_type.currentTextChanged.connect(self.on_type_change)
        self.btn_cncl.clicked.connect(self.reject)
        self.btn_sav.clicked.connect(self.accept)

    def on_type_change(self, t):
        if t == "DISCOUNT": self.stack.setCurrentIndex(1)
        elif t == "buyXGetY": self.stack.setCurrentIndex(2)
        else: self.stack.setCurrentIndex(0)

    def set_product_choices(self, products):
        self.inp_target_pid.clear(); self.inp_buy_pid.clear(); self.inp_free_pid.clear()
        default = "Semua Produk / Tidak dipilih"
        self.inp_target_pid.addItem(default, 0); self.inp_buy_pid.addItem(default, 0); self.inp_free_pid.addItem(default, 0)

        for p in products:
            txt = f"{p.name} (ID: {p.productID})"
            self.inp_target_pid.addItem(txt, p.productID)
            self.inp_buy_pid.addItem(txt, p.productID)
            self.inp_free_pid.addItem(txt, p.productID)

    def set_combo_selection(self, combo, pid):
        if pid is None: return
        idx = combo.findData(pid)
        if idx >= 0: combo.setCurrentIndex(idx)

    def get_data(self):
        d = {
            "id": self.inp_id.text(), "name": self.inp_name.text(), "type": self.inp_type.currentText(),
            "start": self.inp_start.date().toString("yyyy-MM-dd"), "end": self.inp_end.date().toString("yyyy-MM-dd"),
            "active": 1 if self.chk_active.isChecked() else 0,
            "disc_type": None, "disc_val": 0, "target_pid": 0, "buy_qty": 0, "free_qty": 0, "buy_pid": 0, "free_pid": 0
        }
        
        def get_id(combo):
            val = combo.currentData()
            return int(val) if val is not None else 0

        if d["type"] == "DISCOUNT":
            d["disc_type"] = self.inp_disc_type.currentText()
            try: d["disc_val"] = float(self.inp_disc_val.text())
            except: pass
            d["target_pid"] = get_id(self.inp_target_pid)
        elif d["type"] == "buyXGetY":
            try: d["buy_qty"] = int(self.inp_buy_qty.text())
            except: pass
            try: d["free_qty"] = int(self.inp_free_qty.text())
            except: pass
            d["buy_pid"] = get_id(self.inp_buy_pid)
            d["free_pid"] = get_id(self.inp_free_pid)
        return d