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
class PromoForm(QDialog):
    def __init__(self, parent=None, title="Form Promo"):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.resize(550, 700) 
        self.setStyleSheet(f"background-color: white; font-family: 'Segoe UI', sans-serif;")
        self.setup_form()

    def setup_form(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30); layout.setSpacing(15)

        lbl = QLabel(self.windowTitle())
        lbl.setStyleSheet(f"font-size: 20px; font-weight: 800; color: {COLORS['primary']}; margin-bottom: 10px;")
        layout.addWidget(lbl)

        form = QFormLayout()
        form.setVerticalSpacing(15); form.setHorizontalSpacing(20)

        # Style input standar
        style_input = f"""
            QLineEdit, QComboBox, QDateEdit {{
                border: 1px solid {COLORS['border']}; 
                border-radius: 5px; 
                padding: 8px; 
                background-color: #fafafa;
            }}
            QLineEdit:focus, QComboBox:focus, QDateEdit:focus {{
                border: 1px solid {COLORS['primary']};
                background-color: #ffffff;
            }}
        """
        self.setStyleSheet(style_input)

        self.inp_id = QLineEdit(); self.inp_id.setPlaceholderText("(Auto)"); self.inp_id.setReadOnly(True)
        self.inp_id.setStyleSheet("background-color: #f0f0f0; color: #aaa; border: 1px solid #ccc;")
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
        self.chk_active.setStyleSheet(f"QCheckBox {{ color: {COLORS['text_dark']}; font-weight: bold; }}")
        form.addRow("", self.chk_active)

        layout.addLayout(form)

        # --- DYNAMIC AREA (FIX TRIPLE LAYER) ---
        # Menggunakan Frame dengan style flat dan border tipis
        self.dyn_frame = QFrame()
        self.dyn_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa; 
                border-radius: 8px; 
                border: 1px solid #dee2e6; 
            }
        """)
        
        d_l = QVBoxLayout(self.dyn_frame)
        d_l.setContentsMargins(20, 20, 20, 20)
        self.stack = QStackedWidget()
        d_l.addWidget(self.stack)
        layout.addWidget(self.dyn_frame)

        # --- HELPER: Searchable ComboBox ---
        def create_searchable_combo():
            cb = QComboBox()
            cb.setEditable(True) 
            cb.setInsertPolicy(QComboBox.NoInsert)
            cb.completer().setCompletionMode(QCompleter.PopupCompletion)
            cb.completer().setFilterMode(Qt.MatchContains)
            return cb

        self.stack.addWidget(QWidget()) # Halaman kosong (index 0)
        
        # --- Page 1: Discount ---
        p1 = QWidget(); f1 = QFormLayout(p1); f1.setContentsMargins(0,0,0,0)
        self.inp_disc_type = QComboBox(); self.inp_disc_type.addItems(["PERCENT", "FIXED"])
        self.inp_disc_val = QLineEdit(); self.inp_disc_val.setPlaceholderText("Nominal")
        
        # Ganti QLineEdit dengan Searchable Combo
        self.inp_target_pid = create_searchable_combo()
        self.inp_target_pid.setPlaceholderText("Ketik nama produk...")
        
        f1.addRow("Jenis", self.inp_disc_type)
        f1.addRow("Nilai", self.inp_disc_val)
        f1.addRow("Target Produk", self.inp_target_pid)
        self.stack.addWidget(p1)

        # --- Page 2: BOGO (Buy X Get Y) ---
        p2 = QWidget(); f2 = QFormLayout(p2); f2.setContentsMargins(0,0,0,0)
        
        self.inp_buy_qty = QLineEdit(); self.inp_buy_qty.setPlaceholderText("Jml")
        self.inp_buy_pid = create_searchable_combo(); self.inp_buy_pid.setPlaceholderText("Cari produk beli...")
        
        self.inp_free_qty = QLineEdit(); self.inp_free_qty.setPlaceholderText("Jml")
        self.inp_free_pid = create_searchable_combo(); self.inp_free_pid.setPlaceholderText("Cari produk gratis...")
        
        # Separator visual
        sep = QFrame(); sep.setFrameShape(QFrame.HLine); sep.setStyleSheet("background-color: #ddd; margin: 10px 0;")

        f2.addRow(QLabel("<b>Syarat Pembelian:</b>"))
        f2.addRow("Beli Qty", self.inp_buy_qty)
        f2.addRow("Produk Beli", self.inp_buy_pid)
        f2.addRow(sep)
        f2.addRow(QLabel("<b>Hadiah:</b>"))
        f2.addRow("Gratis Qty", self.inp_free_qty)
        f2.addRow("Produk Gratis", self.inp_free_pid)
        self.stack.addWidget(p2)

        layout.addStretch()

        b_lay = QHBoxLayout()
        self.btn_cncl = QPushButton("Batal"); self.btn_cncl.setCursor(Qt.PointingHandCursor)
        self.btn_cncl.setStyleSheet(f"border: 1px solid {COLORS['border']}; background: white; padding: 10px; border-radius: 5px;")
        self.btn_sav = QPushButton("Simpan Data"); self.btn_sav.setCursor(Qt.PointingHandCursor)
        self.btn_sav.setStyleSheet(f"border: none; background: {COLORS['primary']}; color: white; padding: 10px; border-radius: 5px; font-weight: bold;")
        b_lay.addWidget(self.btn_cncl); b_lay.addWidget(self.btn_sav)
        layout.addLayout(b_lay)

        self.inp_type.currentTextChanged.connect(self.on_type_change)
        self.btn_cncl.clicked.connect(self.reject)
        self.btn_sav.clicked.connect(self.accept)

    def on_type_change(self, t):
        if t == "DISCOUNT": self.stack.setCurrentIndex(1)
        elif t == "buyXGetY": self.stack.setCurrentIndex(2)
        else: self.stack.setCurrentIndex(0)

    # --- FUNGSI BARU: Inject Data Produk ke Dropdown ---
    def set_product_choices(self, products):
        """
        products: List of Product Objects (dari ProductModel)
        """
        # Bersihkan item lama
        self.inp_target_pid.clear()
        self.inp_buy_pid.clear()
        self.inp_free_pid.clear()

        # Opsi Default
        default_item = "Semua Produk / Tidak dipilih"
        self.inp_target_pid.addItem(default_item, 0)
        self.inp_buy_pid.addItem(default_item, 0)
        self.inp_free_pid.addItem(default_item, 0)

        for p in products:
            # Teks: Nama + ID (Agar user tetap bisa melihat ID-nya)
            display_text = f"{p.name} (ID: {p.productID})"
            
            # Param 1: Teks Tampil
            # Param 2: UserData (ID Asli untuk disimpan ke DB)
            self.inp_target_pid.addItem(display_text, p.productID)
            self.inp_buy_pid.addItem(display_text, p.productID)
            self.inp_free_pid.addItem(display_text, p.productID)

    def set_combo_selection(self, combo, pid):
        """Helper untuk auto-select item dropdown berdasarkan ID"""
        if pid is None: return
        idx = combo.findData(pid) # Cari index berdasarkan UserData (ID)
        if idx >= 0:
            combo.setCurrentIndex(idx)

    def get_data(self):
        d = {
            "id": self.inp_id.text(), "name": self.inp_name.text(), "type": self.inp_type.currentText(),
            "start": self.inp_start.date().toString("yyyy-MM-dd"), "end": self.inp_end.date().toString("yyyy-MM-dd"),
            "active": 1 if self.chk_active.isChecked() else 0,
            "disc_type": None, "disc_val": 0, "target_pid": 0, "buy_qty": 0, "free_qty": 0, "buy_pid": 0, "free_pid": 0
        }
        
        # Helper: Ambil ID dari UserData Dropdown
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