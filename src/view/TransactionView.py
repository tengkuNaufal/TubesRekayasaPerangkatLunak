from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit,
    QScrollArea, QFrame, QGridLayout, QGraphicsDropShadowEffect, QSizePolicy,
    QSpacerItem, QToolButton, QAbstractScrollArea
)
from PyQt5.QtGui import QPixmap, QCursor, QIcon, QColor, QIntValidator
from PyQt5.QtCore import Qt, QSize

class TransactionView(QWidget):
    def __init__(self,logoutCallback=None):
        super().__init__()
        self.logoutCallback = logoutCallback
        self.setWindowTitle("Cashync POS - Cashier Terminal")
        self.setMinimumSize(1280, 800)
        
        # --- Setup Styling Variable ---
        self.color_primary = "#104E3A"  # Dark Green
        self.color_accent = "#FFC107"   # Yellow/Gold
        self.color_bg = "#F8F9FA"       # Light Gray/White
        self.color_danger = "#d9534f"   # Red
        self.color_disabled = "#A0A0A0" # Gray for disabled button
        
        self.setStyleSheet(f"background-color: {self.color_bg}; font-family: 'Segoe UI', sans-serif;")

        self.product_cards = []
        self.order_items = []
        self.payment_method = "Cash"
        self.category_buttons = []
        self.current_total_value = 0 

        # --- Main Layout ---
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(25)

        # =================================================================
        # BAGIAN KIRI (CATALOG)
        # =================================================================
        left_container = QVBoxLayout()
        left_container.setSpacing(20)

        # 1. Header
        header_layout = QHBoxLayout()
        logo_label = QLabel("ca⚡ync")
        logo_label.setStyleSheet(f"font-size: 24px; font-weight: 900; color: {self.color_primary};")
        
        subtitle_layout = QVBoxLayout()
        title_app = QLabel("Cashync POS")
        title_app.setStyleSheet(f"font-size: 16px; font-weight: bold; color: {self.color_primary};")
        subtitle_app = QLabel("Cashier Terminal")
        subtitle_app.setStyleSheet("font-size: 12px; color: gray;")
        subtitle_layout.addWidget(title_app)
        subtitle_layout.addWidget(subtitle_app)
        
        self.logout_btn = QPushButton("Logout")
        self.logout_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.logout_btn.setStyleSheet("""
            QPushButton { color: #555; border: none; font-weight: bold; text-align: right; }
            QPushButton:hover { color: #d9534f; }
        """)
        self.logout_btn.clicked.connect(self.handleLogout)

        header_layout.addWidget(logo_label)
        header_layout.addSpacing(10)
        header_layout.addLayout(subtitle_layout)
        header_layout.addStretch()
        header_layout.addWidget(self.logout_btn)
        left_container.addLayout(header_layout)

        # 2. Search Bar
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("🔍 Cari produk...")
        self.search_box.setFixedHeight(45)
        self.search_box.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd; border-radius: 12px; padding-left: 15px; font-size: 14px; background-color: white;
            }
            QLineEdit:focus { border: 1px solid #104E3A; }
        """)
        left_container.addWidget(self.search_box)

        # 3. Categories
        self.category_buttons_layout = QHBoxLayout()
        self.category_buttons_layout.setSpacing(10)
        self.category_buttons_layout.setAlignment(Qt.AlignLeft)
        left_container.addLayout(self.category_buttons_layout)

        # 4. Product Grid
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background-color: transparent;")
        
        self.scroll_layout = QGridLayout(scroll_content)
        self.scroll_layout.setSpacing(20)
        self.scroll_layout.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        
        scroll.setWidget(scroll_content)
        left_container.addWidget(scroll)

        main_layout.addLayout(left_container, 65)

        # =================================================================
        # BAGIAN KANAN (CART & PAYMENT)
        # =================================================================
        right_container = QVBoxLayout()
        right_container.setSpacing(15)
        
        # --- Member Info ---
        member_box = QFrame()
        member_box.setStyleSheet(f"background-color: {self.color_primary}; border-radius: 15px;")
        member_box.setFixedHeight(70)
        self.add_shadow(member_box)
        
        mb_layout = QHBoxLayout(member_box)
        mb_layout.setContentsMargins(20, 10, 20, 10)
        
        mb_info = QVBoxLayout()
        mb_lbl_title = QLabel("Member")
        mb_lbl_title.setStyleSheet("color: #A0Ceb6; font-size: 10px;")
        self.member_label = QLabel("Ashkar")
        self.member_label.setStyleSheet("color: white; font-size: 16px; font-weight: bold;")
        mb_info.addWidget(mb_lbl_title)
        mb_info.addWidget(self.member_label)
        
        self.clear_member_btn = QPushButton("Clear")
        self.clear_member_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.clear_member_btn.setStyleSheet("""
            QPushButton { color: white; border: 1px solid rgba(255,255,255,0.5); border-radius: 10px; padding: 5px 15px; font-size: 11px;}
            QPushButton:hover { background-color: rgba(255,255,255,0.1); }
        """)
        mb_layout.addLayout(mb_info)
        mb_layout.addStretch()
        mb_layout.addWidget(self.clear_member_btn)
        right_container.addWidget(member_box)

        # --- Order Header ---
        oo_header = QHBoxLayout()
        self.order_title = QLabel("Order Overview")
        self.order_title.setStyleSheet(f"font-size: 18px; font-weight: bold; color: {self.color_primary};")
        self.clear_all_btn = QPushButton("Clear All")
        self.clear_all_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.clear_all_btn.setStyleSheet("color: #d9534f; font-weight: bold; border: none;")
        oo_header.addWidget(self.order_title)
        oo_header.addStretch()
        oo_header.addWidget(self.clear_all_btn)
        right_container.addLayout(oo_header)

        # --- Order List ---
        order_scroll = QScrollArea()
        order_scroll.setWidgetResizable(True)
        order_scroll.setStyleSheet("border: none; background-color: transparent;")
        order_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        self.order_content = QWidget()
        self.order_content.setStyleSheet("background-color: transparent;")
        self.order_layout = QVBoxLayout(self.order_content)
        self.order_layout.setSpacing(15)
        self.order_layout.setAlignment(Qt.AlignTop)
        
        order_scroll.setWidget(self.order_content)
        right_container.addWidget(order_scroll)

        # --- Subtotal ---
        subtotal_layout = QHBoxLayout()
        self.subtotal_label = QLabel("Rp 0")
        self.subtotal_label.setStyleSheet(f"font-size: 18px; font-weight: bold; color: {self.color_primary};")
        subtotal_layout.addWidget(QLabel("Subtotal", styleSheet="font-size: 14px; color: gray;"))
        subtotal_layout.addStretch()
        subtotal_layout.addWidget(self.subtotal_label)
        right_container.addLayout(subtotal_layout)

        # --- Total Box ---
        total_box = QFrame()
        total_box.setStyleSheet(f"background-color: {self.color_primary}; border-radius: 15px; color: white;")
        total_box.setFixedHeight(80)
        self.add_shadow(total_box)
        tb_layout = QVBoxLayout(total_box)
        tb_layout.setContentsMargins(20, 15, 20, 15)
        self.total_amount_label = QLabel("Rp 0")
        self.total_amount_label.setStyleSheet("color: white; font-size: 22px; font-weight: bold;")
        tb_layout.addWidget(QLabel("Total Pembayaran", styleSheet="color: #A0Ceb6; font-size: 12px;"))
        tb_layout.addWidget(self.total_amount_label)
        right_container.addWidget(total_box)

        # --- Payment Methods ---
        right_container.addWidget(QLabel("Metode Pembayaran", styleSheet="font-size: 12px; font-weight: bold; color: #555;"))
        
        method_row = QHBoxLayout()
        method_row.setSpacing(10)
        
        self.cash_btn = self.create_payment_btn("Cash", "img/cash_icon.png") 
        self.card_btn = self.create_payment_btn("Card", "img/card_icon.png")
        self.ewallet_btn = self.create_payment_btn("E-Wallet", "img/qr_icon.png")
        
        self.cash_btn.setChecked(True)
        
        method_row.addWidget(self.cash_btn)
        method_row.addWidget(self.card_btn)
        method_row.addWidget(self.ewallet_btn)
        right_container.addLayout(method_row)
        
        # --- Dynamic Input Area (Stacked Logic) ---
        
        # 1. CASH INPUT CONTAINER
        self.cash_container = QWidget()
        cash_layout = QVBoxLayout(self.cash_container)
        cash_layout.setContentsMargins(0, 0, 0, 0)
        
        self.cash_input = QLineEdit()
        self.cash_input.setPlaceholderText("Masukkan nominal (Rp)")
        self.cash_input.setValidator(QIntValidator(0, 999999999))
        self.cash_input.setFixedHeight(45)
        self.cash_input.setStyleSheet("""
            QLineEdit { border: 1px solid #ddd; border-radius: 10px; padding: 10px; font-size: 16px; }
            QLineEdit:focus { border: 1px solid #104E3A; background-color: #F9FDFB; }
        """)
        
        # Quick Money Buttons
        quick_money_layout = QHBoxLayout()
        self.btn_money_pas = self.create_quick_money_btn("Uang Pas")
        self.btn_money_50 = self.create_quick_money_btn("+50K")
        self.btn_money_100 = self.create_quick_money_btn("+100K")
        
        quick_money_layout.addWidget(self.btn_money_pas)
        quick_money_layout.addWidget(self.btn_money_50)
        quick_money_layout.addWidget(self.btn_money_100)
        
        # Kembalian Label
        self.change_label = QLabel("Kembalian: Rp 0")
        self.change_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #333; margin-top: 5px;")

        cash_layout.addWidget(self.cash_input)
        cash_layout.addLayout(quick_money_layout)
        cash_layout.addWidget(self.change_label)
        
        # 2. CARD INPUT CONTAINER
        self.card_input = QLineEdit()
        self.card_input.setPlaceholderText("Masukkan Nomor Kartu / Referensi")
        self.card_input.setFixedHeight(45)
        self.card_input.setStyleSheet("""
            QLineEdit { background-color: #F0F0F0; border: none; border-radius: 8px; padding: 10px; }
            QLineEdit:focus { border: 1px solid #104E3A; background-color: #fff; }
        """)
        self.card_input.hide() # Hidden by default (Cash active)

        # Add to layout
        right_container.addWidget(self.cash_container)
        right_container.addWidget(self.card_input)

        # --- Confirm Button ---
        self.confirm_btn = QPushButton("Konfirmasi Pembayaran")
        self.confirm_btn.setFixedHeight(50)
        self.confirm_btn.setCursor(QCursor(Qt.PointingHandCursor))
        # Default style (Disabled gray)
        self.confirm_btn.setEnabled(False)
        self.confirm_btn.setStyleSheet(f"""
            QPushButton {{ background-color: {self.color_disabled}; color: white; font-size: 14px; font-weight: bold; border-radius: 12px; border: none; }}
        """)
        self.add_shadow(self.confirm_btn)
        right_container.addWidget(self.confirm_btn)

        main_layout.addLayout(right_container, 35)
        
        # --- CONNECT SIGNALS ---
        self.clear_all_btn.clicked.connect(self.reset_order)
        
        # Validasi Pembayaran (Real-time check)
        self.cash_input.textChanged.connect(self.validate_payment_status)
        self.card_input.textChanged.connect(self.validate_payment_status)
        
        # Quick Money Logic
        self.btn_money_pas.clicked.connect(self.set_money_pas)
        self.btn_money_50.clicked.connect(lambda: self.add_quick_money(50000))
        self.btn_money_100.clicked.connect(lambda: self.add_quick_money(100000))

    # =================================================================
    # UI HELPER METHODS
    # =================================================================
    def handleLogout(self):
        self.close(); self.logoutCallback()

    def add_shadow(self, widget):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20); shadow.setXOffset(0); shadow.setYOffset(5)
        shadow.setColor(QColor(0, 0, 0, 30))
        widget.setGraphicsEffect(shadow)

    def create_category_button(self, label):
        btn = QPushButton(label)
        btn.setCheckable(True)
        btn.setCursor(QCursor(Qt.PointingHandCursor))
        btn.setFixedHeight(35)
        btn.setStyleSheet(f"""
            QPushButton {{ background-color: white; color: #555; border: 1px solid #ddd; border-radius: 17px; padding: 0 20px; font-weight: 600; }}
            QPushButton:checked {{ background-color: {self.color_primary}; color: white; border: none; }}
        """)
        return btn

    def create_payment_btn(self, text, icon_path=""):
        btn = QToolButton()
        btn.setText(text)
        if icon_path: btn.setIcon(QIcon(icon_path))
        else: btn.setIcon(QIcon())
        btn.setIconSize(QSize(32, 32))
        btn.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
        btn.setCheckable(True)
        btn.setCursor(QCursor(Qt.PointingHandCursor))
        btn.setFixedSize(100, 80)
        btn.setStyleSheet(f"""
            QToolButton {{ background-color: white; border: 1px solid #ddd; border-radius: 12px; font-weight: bold; color: #555; padding: 5px; }}
            QToolButton:checked {{ background-color: {self.color_accent}; color: #333; border: 1px solid {self.color_accent}; }}
        """)
        return btn

    def create_quick_money_btn(self, text):
        btn = QPushButton(text)
        btn.setCursor(QCursor(Qt.PointingHandCursor))
        btn.setFixedHeight(35)
        btn.setStyleSheet("""
            QPushButton { background-color: #e9ecef; border: none; border-radius: 5px; font-weight: bold; color: #495057; }
            QPushButton:hover { background-color: #dee2e6; }
        """)
        return btn

    def create_product_card(self, name, price, img_file, category):
        card = QFrame(); card.setFixedSize(180, 220)
        card.setStyleSheet("""
            QFrame { background-color: white; border-radius: 15px; border: 1px solid #f0f0f0; }
            QFrame:hover { border: 1px solid #104E3A; }
        """)
        self.add_shadow(card)
        
        card.product_name = name; card.product_price = price; card.product_category = category

        layout = QVBoxLayout(card); layout.setContentsMargins(10, 10, 10, 10)
        pic = QLabel(); pic.setAlignment(Qt.AlignCenter)
        pix = QPixmap(img_file)
        if not pix.isNull(): pic.setPixmap(pix.scaled(140, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        else: pic.setText("No Image")
        
        name_lbl = QLabel(name); name_lbl.setWordWrap(True)
        name_lbl.setStyleSheet("font-weight: bold; font-size: 14px; border: none; margin-top: 5px;")
        price_lbl = QLabel(f"Rp {price:,.0f}"); price_lbl.setStyleSheet(f"color: {self.color_primary}; font-weight: bold; border: none;")
        
        layout.addWidget(pic); layout.addWidget(name_lbl); layout.addWidget(price_lbl); layout.addStretch()
        return card

    # =================================================================
    # LOGIC ITEM ORDER
    # =================================================================
    def append_order_item(self, name, price, product_promo=None):
        row_frame = QFrame()
        row_frame.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #eee;")
        row_frame.setFixedHeight(100)
        
        layout = QVBoxLayout(row_frame); layout.setContentsMargins(12, 12, 12, 12); layout.setSpacing(5)
        
        top_layout = QHBoxLayout()
        name_label = QLabel(name); name_label.setStyleSheet("font-weight: bold; font-size: 13px; border: none;")
        del_btn = QPushButton("🗑"); del_btn.setFixedSize(25, 25); del_btn.setCursor(QCursor(Qt.PointingHandCursor))
        del_btn.setStyleSheet("color: #d9534f; border: none; background: transparent; font-size: 16px;")
        top_layout.addWidget(name_label); top_layout.addStretch(); top_layout.addWidget(del_btn)
        
        price_info = f"Rp {price:,.0f}"
        if product_promo and product_promo.promoType == "DISCOUNT" and product_promo.isValid(): price_info += f" (Disc {product_promo.discountValue}%)"
        elif product_promo and product_promo.promoType == "BUY_X_GET_Y" and product_promo.isValid(): price_info += f" (B{product_promo.buyQty}G{product_promo.freeQty})"
        lbl_unit_price = QLabel(price_info); lbl_unit_price.setStyleSheet("color: gray; font-size: 11px; border: none;")

        btm_layout = QHBoxLayout()
        qty_box = QFrame(); qty_box.setFixedSize(90, 30); qty_box.setStyleSheet("background-color: #f8f8f8; border-radius: 5px;")
        qty_layout = QHBoxLayout(qty_box); qty_layout.setContentsMargins(0,0,0,0); qty_layout.setSpacing(0)
        
        btn_minus = QPushButton("-"); btn_minus.setFixedSize(25, 30); btn_minus.setCursor(QCursor(Qt.PointingHandCursor))
        btn_minus.setStyleSheet("border:none; color: #555; font-weight: bold;")
        qty_label = QLabel("1"); qty_label.setAlignment(Qt.AlignCenter); qty_label.setStyleSheet("border:none; font-weight: bold;")
        btn_plus = QPushButton("+"); btn_plus.setFixedSize(25, 30); btn_plus.setCursor(QCursor(Qt.PointingHandCursor))
        btn_plus.setStyleSheet(f"border:none; background-color: {self.color_primary}; color: white; border-radius: 4px;")
        
        qty_layout.addWidget(btn_minus); qty_layout.addWidget(qty_label); qty_layout.addWidget(btn_plus)
        lbl_total_item = QLabel(f"Rp {price:,.0f}"); lbl_total_item.setStyleSheet(f"color: {self.color_primary}; font-weight: bold; border: none;")
        btm_layout.addWidget(qty_box); btm_layout.addStretch(); btm_layout.addWidget(lbl_total_item)

        layout.addLayout(top_layout); layout.addWidget(lbl_unit_price); layout.addLayout(btm_layout)

        item_data = {
            "frame": row_frame, "name": name, "price": price, "qty": 1, "promo": product_promo, "free_qty": 0,
            "qty_label": qty_label, "lbl_qty": qty_label, 
            "lbl_total_item": lbl_total_item, "btn_plus": btn_plus, "btn_minus": btn_minus, "btn_del": del_btn
        }

        self.order_items.append(item_data)
        self.order_layout.addWidget(row_frame)
        
        del_btn.clicked.connect(lambda: self.delete_order_item(item_data))
        btn_plus.clicked.connect(lambda: self.change_qty(item_data, 1))
        btn_minus.clicked.connect(lambda: self.change_qty(item_data, -1))
        
        # Validasi ulang saat item bertambah
        self.validate_payment_status()

    def change_qty(self, item, delta):
        new_qty = item["qty"] + delta
        if new_qty < 1: return 
        item["qty"] = new_qty
        item["qty_label"].setText(str(new_qty))
        self.update_totals()

    def delete_order_item(self, item):
        self.order_layout.removeWidget(item["frame"])
        item["frame"].deleteLater()
        if item in self.order_items: self.order_items.remove(item)
        self.update_totals()

    def reset_order(self):
        for item in self.order_items:
            self.order_layout.removeWidget(item["frame"])
            item["frame"].deleteLater()
        self.order_items.clear()
        self.update_totals()

    def update_totals(self):
        subtotal = 0
        for item in self.order_items:
            qty = item["qty"]; price = item["price"]; promo = item.get("promo"); paid_qty = qty
            if promo and promo.promoType == "BUY_X_GET_Y" and promo.isValid():
                group_size = promo.buyQty + promo.freeQty
                num_groups = qty // group_size
                total_free_items = num_groups * promo.freeQty
                paid_qty = qty - total_free_items
            
            row_total = price * paid_qty
            item["lbl_total_item"].setText(f"Rp {row_total:,.0f}")
            subtotal += row_total

        self.current_total_value = subtotal
        self.subtotal_label.setText(f"Rp {subtotal:,.0f}")
        self.total_amount_label.setText(f"Rp {subtotal:,.0f}")
        
        self.validate_payment_status()

    # =================================================================
    # PAYMENT & VALIDATION LOGIC (UPDATED)
    # =================================================================
    def select_method(self, btn):
        self.cash_btn.setChecked(False)
        self.card_btn.setChecked(False)
        self.ewallet_btn.setChecked(False)
        btn.setChecked(True)
        self.payment_method = btn.text()
        
        # Atur Visibility Container
        if btn.text() == "Cash":
            self.cash_container.show()
            self.card_input.hide()
            self.cash_input.setFocus()
        elif btn.text() == "Card":
            self.cash_container.hide()
            self.card_input.show()
            self.card_input.setFocus()
        else: # E-Wallet
            self.cash_container.hide()
            self.card_input.hide()
            
        # Panggil Validasi segera saat pindah tab
        self.validate_payment_status()

    def add_quick_money(self, amount):
        current_text = self.cash_input.text()
        if not current_text.isdigit(): current_val = 0
        else: current_val = int(current_text)
        self.cash_input.setText(str(current_val + amount))
        
    def set_money_pas(self):
        self.cash_input.setText(str(int(self.current_total_value)))

    # --- FUNGSI VALIDASI UTAMA ---
    def validate_payment_status(self):
        # Default: Disable dulu
        is_valid = False
        
        # Cek jika keranjang kosong -> selalu disable
        if not self.order_items:
            self.set_confirm_enabled(False)
            return

        # LOGIKA PER METODE
        if self.payment_method == "Cash":
            # Validasi Nominal Uang
            text = self.cash_input.text()
            cash_paid = int(text) if text.isdigit() else 0
            diff = cash_paid - self.current_total_value
            
            # Update Label Kembalian
            if diff >= 0:
                self.change_label.setText(f"Kembalian: Rp {diff:,.0f}")
                self.change_label.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {self.color_primary}; margin-top: 5px;")
                is_valid = True
            else:
                self.change_label.setText(f"Kurang: Rp {diff:,.0f}")
                self.change_label.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {self.color_danger}; margin-top: 5px;")
                is_valid = False

        elif self.payment_method == "Card":
            # Validasi Input Kartu (Harus ada isi)
            if self.card_input.text().strip():
                is_valid = True
            else:
                is_valid = False

        elif self.payment_method == "E-Wallet":
            # E-Wallet selalu valid (Asumsi scan di alat terpisah/otomatis)
            is_valid = True

        # Terapkan state ke tombol
        self.set_confirm_enabled(is_valid)

    def set_confirm_enabled(self, enabled):
        self.confirm_btn.setEnabled(enabled)
        if enabled:
            self.confirm_btn.setStyleSheet(f"""
                QPushButton {{ background-color: {self.color_primary}; color: white; font-size: 14px; font-weight: bold; border-radius: 12px; border: none; }}
                QPushButton:hover {{ background-color: #0D3E2E; }}
            """)
        else:
            self.confirm_btn.setStyleSheet(f"""
                QPushButton {{ background-color: {self.color_disabled}; color: white; font-size: 14px; font-weight: bold; border-radius: 12px; border: none; }}
            """)

    # =================================================================
    # FILTERING
    # =================================================================
    def select_category(self, category):
        for btn in self.category_buttons:
            if btn.text() == category: btn.setChecked(True)
            else: btn.setChecked(False)

    def filter_products(self, category):
        pass 

    def filter_products_advanced(self, category, keyword):
        for i in reversed(range(self.scroll_layout.count())):
            item = self.scroll_layout.itemAt(i)
            if item.widget(): item.widget().setParent(None)
        
        row, col = 0, 0
        for card in self.product_cards:
            match_category = (category == "All" or card.product_category == category)
            match_keyword = (keyword in card.product_name.lower())

            if match_category and match_keyword:
                self.scroll_layout.addWidget(card, row, col)
                col += 1
                if col == 4: col = 0; row += 1
    
    def handleLogout(self):
        self.close()
        if self.logoutCallback:
            self.logoutCallback()