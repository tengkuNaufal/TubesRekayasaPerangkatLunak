from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit,
    QScrollArea, QFrame, QGridLayout, QGraphicsDropShadowEffect, QSizePolicy,
    QSpacerItem
)
from PyQt5.QtGui import QPixmap, QCursor, QIcon, QColor, QFont
from PyQt5.QtCore import Qt, QSize

class TransactionView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cashync POS - Cashier Terminal")
        self.setMinimumSize(1280, 800)
        
        self.color_primary = "#104E3A"  
        self.color_accent = "#FFC107"   
        self.color_bg = "#F8F9FA"       
        self.color_text = "#333333"
        
        self.setStyleSheet(f"background-color: {self.color_bg}; font-family: 'Segoe UI', sans-serif;")

        self.product_cards = []
        self.order_items = []
        self.payment_method = "Cash"
        self.category_buttons = []

        # Main Layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(25)

        left_container = QVBoxLayout()
        left_container.setSpacing(20)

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
        self.logout_btn.setIcon(QIcon("img/logout_icon.png")) 
        self.logout_btn.setStyleSheet("""
            QPushButton { color: #555; border: none; font-weight: bold; text-align: right; }
            QPushButton:hover { color: #d9534f; }
        """)

        header_layout.addWidget(logo_label)
        header_layout.addSpacing(10)
        header_layout.addLayout(subtitle_layout)
        header_layout.addStretch()
        header_layout.addWidget(self.logout_btn)
        
        left_container.addLayout(header_layout)

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("🔍 Cari produk...")
        self.search_box.setFixedHeight(45)
        self.search_box.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 12px;
                padding-left: 15px;
                font-size: 14px;
                background-color: white;
            }
            QLineEdit:focus { border: 1px solid #104E3A; }
        """)
        left_container.addWidget(self.search_box)

        self.category_buttons_layout = QHBoxLayout()
        self.category_buttons_layout.setSpacing(10)
        self.category_buttons_layout.setAlignment(Qt.AlignLeft)
        left_container.addLayout(self.category_buttons_layout)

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

        right_container = QVBoxLayout()
        right_container.setSpacing(15)
        
        member_box = QFrame()
        member_box.setStyleSheet(f"""
            QFrame {{
                background-color: {self.color_primary};
                border-radius: 15px;
            }}
        """)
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

        order_scroll = QScrollArea()
        order_scroll.setWidgetResizable(True)
        order_scroll.setStyleSheet("border: none; background-color: transparent;")
        
        self.order_content = QWidget()
        self.order_content.setStyleSheet("background-color: transparent;")
        self.order_layout = QVBoxLayout(self.order_content)
        self.order_layout.setSpacing(15)
        self.order_layout.setAlignment(Qt.AlignTop)
        
        order_scroll.setWidget(self.order_content)
        right_container.addWidget(order_scroll)

        subtotal_layout = QHBoxLayout()
        lbl_sub = QLabel("Subtotal")
        lbl_sub.setStyleSheet("font-size: 14px; color: gray;")
        self.subtotal_label = QLabel("Rp 0")
        self.subtotal_label.setStyleSheet(f"font-size: 18px; font-weight: bold; color: {self.color_primary};")
        
        subtotal_layout.addWidget(lbl_sub)
        subtotal_layout.addStretch()
        subtotal_layout.addWidget(self.subtotal_label)
        right_container.addLayout(subtotal_layout)

        total_box = QFrame()
        total_box.setStyleSheet(f"""
            background-color: {self.color_primary};
            border-radius: 15px;
            color: white;
        """)
        total_box.setFixedHeight(80)
        self.add_shadow(total_box)
        
        tb_layout = QVBoxLayout(total_box)
        tb_layout.setContentsMargins(20, 15, 20, 15)
        
        lbl_tot_title = QLabel("Total Pembayaran")
        lbl_tot_title.setStyleSheet("color: #A0Ceb6; font-size: 12px;")
        self.total_amount_label = QLabel("Rp 0")
        self.total_amount_label.setStyleSheet("color: white; font-size: 22px; font-weight: bold;")
        
        tb_layout.addWidget(lbl_tot_title)
        tb_layout.addWidget(self.total_amount_label)
        right_container.addWidget(total_box)

        lbl_method = QLabel("Metode Pembayaran")
        lbl_method.setStyleSheet("font-size: 12px; font-weight: bold; color: #555;")
        right_container.addWidget(lbl_method)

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

        self.card_input = QLineEdit()
        self.card_input.setPlaceholderText("Nomor Kartu (Jika Card)")
        self.card_input.setStyleSheet("""
            QLineEdit {
                background-color: #F0F0F0; border: none; border-radius: 8px; padding: 10px;
            }
        """)
        right_container.addWidget(self.card_input)

        self.confirm_btn = QPushButton("Konfirmasi Pembayaran")
        self.confirm_btn.setFixedHeight(50)
        self.confirm_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.confirm_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {self.color_primary};
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 12px;
            }}
            QPushButton:hover {{ background-color: #0D3E2E; }}
            QPushButton:pressed {{ background-color: #092D21; }}
        """)
        self.add_shadow(self.confirm_btn)
        right_container.addWidget(self.confirm_btn)

        main_layout.addLayout(right_container, 35) 
        
        self.clear_all_btn.clicked.connect(self.reset_order)
    
    def add_shadow(self, widget):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(5)
        shadow.setColor(QColor(0, 0, 0, 30))
        widget.setGraphicsEffect(shadow)

    def create_category_button(self, label):
        btn = QPushButton(label)
        btn.setCheckable(True)
        btn.setCursor(QCursor(Qt.PointingHandCursor))
        btn.setFixedHeight(35)
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: white;
                color: #555;
                border: 1px solid #ddd;
                border-radius: 17px;
                padding: 0 20px;
                font-weight: 600;
            }}
            QPushButton:checked {{
                background-color: {self.color_primary};
                color: white;
                border: none;
            }}
            QPushButton:hover:!checked {{
                background-color: #f0f0f0;
            }}
        """)
        return btn

    def create_product_card(self, name, price, img_file, category):
        card = QFrame()
        card.setFixedSize(180, 220)
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                border: 1px solid #f0f0f0;
            }
            QFrame:hover {
                border: 1px solid #104E3A;
            }
        """)
        self.add_shadow(card)
        
        card.product_name = name
        card.product_price = price
        card.product_category = category

        layout = QVBoxLayout(card)
        layout.setContentsMargins(10, 10, 10, 10)
        
        pic = QLabel()
        pic.setAlignment(Qt.AlignCenter)
        pic.setStyleSheet("border: none; border-radius: 10px; background-color: #f9f9f9;")
        pix = QPixmap(img_file)
        if not pix.isNull():
            pic.setPixmap(pix.scaled(140, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        else:
            pic.setText("No Image")
        
        # Text Info
        name_lbl = QLabel(name)
        name_lbl.setWordWrap(True)
        name_lbl.setStyleSheet("font-weight: bold; font-size: 14px; border: none; margin-top: 5px;")
        name_lbl.setAlignment(Qt.AlignLeft)
        
        price_lbl = QLabel(f"Rp {price:,.0f}")
        price_lbl.setStyleSheet(f"color: {self.color_primary}; font-weight: bold; border: none;")
        
        layout.addWidget(pic)
        layout.addWidget(name_lbl)
        layout.addWidget(price_lbl)
        layout.addStretch()
        
        return card

    def create_payment_btn(self, text, icon_path=""):
        btn = QPushButton(text)
        btn.setCheckable(True)
        btn.setCursor(QCursor(Qt.PointingHandCursor))
        btn.setFixedHeight(60)
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 12px;
                font-weight: bold;
                color: #555;
            }}
            QPushButton:checked {{
                background-color: {self.color_accent}; 
                color: #333;
                border: none;
            }}
        """)
        return btn


    def append_order_item(self, name, price, product_promo=None):
        """
        Membuat widget item di keranjang sesuai desain Figma:
        [ Nama Produk    TrashIcon ]
        [ Harga Satuan             ]
        [ -  Qty  +      Total     ]
        """
        row_frame = QFrame()
        row_frame.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #eee;")
        row_frame.setFixedHeight(100)
        
        layout = QVBoxLayout(row_frame)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(5)

        # Top Row: Name & Delete 
        top_layout = QHBoxLayout()
        name_label = QLabel(name)
        name_label.setStyleSheet("font-weight: bold; font-size: 13px; border: none;")
        
        del_btn = QPushButton("🗑") 
        del_btn.setFixedSize(25, 25)
        del_btn.setCursor(QCursor(Qt.PointingHandCursor))
        del_btn.setStyleSheet("color: #d9534f; border: none; background: transparent; font-size: 16px;")
        
        top_layout.addWidget(name_label)
        top_layout.addStretch()
        top_layout.addWidget(del_btn)
        
        # Middle: Unit Price info (Discount info) 
        price_info = f"Rp {price:,.0f}"
        if product_promo and product_promo.promoType == "DISCOUNT" and product_promo.isValid():
             price_info += f" (Disc {product_promo.discountValue}%)"
        elif product_promo and product_promo.promoType == "BUY_X_GET_Y" and product_promo.isValid():
             price_info += f" (B{product_promo.buyQty}G{product_promo.freeQty})"

        lbl_unit_price = QLabel(price_info)
        lbl_unit_price.setStyleSheet("color: gray; font-size: 11px; border: none;")

        # Bottom Row: Qty Control & Subtotal Item 
        btm_layout = QHBoxLayout()
        
        # Qty Control Box
        qty_box = QFrame()
        qty_box.setFixedSize(90, 30)
        qty_box.setStyleSheet("background-color: #f8f8f8; border-radius: 5px;")
        qty_layout = QHBoxLayout(qty_box)
        qty_layout.setContentsMargins(0,0,0,0)
        qty_layout.setSpacing(0)
        
        btn_minus = QPushButton("-")
        btn_minus.setFixedSize(25, 30)
        btn_minus.setStyleSheet("border:none; color: #555; font-weight: bold;")
        btn_minus.setCursor(QCursor(Qt.PointingHandCursor))

        lbl_qty = QLabel("1")
        lbl_qty.setAlignment(Qt.AlignCenter)
        lbl_qty.setStyleSheet("border:none; font-weight: bold;")
        
        btn_plus = QPushButton("+")
        btn_plus.setFixedSize(25, 30)
        btn_plus.setStyleSheet(f"border:none; background-color: {self.color_primary}; color: white; border-radius: 4px;")
        btn_plus.setCursor(QCursor(Qt.PointingHandCursor))

        qty_layout.addWidget(btn_minus)
        qty_layout.addWidget(lbl_qty)
        qty_layout.addWidget(btn_plus)

        # Total Item Price (Aligned Right)
        lbl_total_item = QLabel(f"Rp {price:,.0f}")
        lbl_total_item.setStyleSheet(f"color: {self.color_primary}; font-weight: bold; border: none;")
        
        btm_layout.addWidget(qty_box)
        btm_layout.addStretch()
        btm_layout.addWidget(lbl_total_item)

        layout.addLayout(top_layout)
        layout.addWidget(lbl_unit_price)
        layout.addLayout(btm_layout)

        # Store references in a dict
        item_data = {
            "frame": row_frame,
            "name": name,
            "price": price,
            "qty": 1,
            "promo": product_promo,
            "free_qty": 0,
            
            # Widgets to update later
            "lbl_qty": lbl_qty,
            "lbl_total_item": lbl_total_item,
            "btn_plus": btn_plus,
            "btn_minus": btn_minus,
            "btn_del": del_btn
        }

        self.order_items.append(item_data)
        self.order_layout.addWidget(row_frame)
        
        del_btn.clicked.connect(lambda: self.delete_order_item(item_data))
        
        btn_plus.clicked.connect(lambda: self.change_qty(item_data, 1))
        btn_minus.clicked.connect(lambda: self.change_qty(item_data, -1))

    def delete_order_item(self, item):
        self.order_layout.removeWidget(item["frame"])
        item["frame"].deleteLater()
        if item in self.order_items:
            self.order_items.remove(item)
        self.update_totals()

    def reset_order(self):
        for item in self.order_items:
            self.order_layout.removeWidget(item["frame"])
            item["frame"].deleteLater()
        self.order_items.clear()
        self.update_totals()

    def change_qty(self, item, delta):
        new_qty = item["qty"] + delta
        if new_qty < 1: return 
        
        item["qty"] = new_qty
        item["lbl_qty"].setText(str(new_qty))

        self.update_totals()

    def update_totals(self):
        subtotal = 0
        
        for item in self.order_items:
            qty = item["qty"]
            price = item["price"]
            
   
            promo = item.get("promo")
            paid_qty = qty 
            
            if promo and promo.promoType == "BUY_X_GET_Y" and promo.isValid():
                group_size = promo.buyQty + promo.freeQty
                num_groups = qty // group_size
                total_free_items = num_groups * promo.freeQty
                paid_qty = qty - total_free_items
                
            row_total = price * paid_qty
            item["lbl_total_item"].setText(f"Rp {row_total:,.0f}")
            
            subtotal += row_total
        self.subtotal_label.setText(f"Rp {subtotal:,.0f}")
        self.total_amount_label.setText(f"Rp {subtotal:,.0f}")

    def select_category(self, category):
        for btn in self.category_buttons:
            if btn.text() == category:
                btn.setChecked(True)
            else:
                btn.setChecked(False)

    def filter_products(self, category):
        # Hide/Show items in Grid
        for i in range(self.scroll_layout.count()):
            widget = self.scroll_layout.itemAt(i).widget()
            if widget:
                if category == "All" or widget.product_category == category:
                    widget.show()
                else:
                    widget.hide()


    def filter_products_advanced(self, category, keyword):
        
        # Detach all
        for i in reversed(range(self.scroll_layout.count())):
            item = self.scroll_layout.itemAt(i)
            if item.widget():
                item.widget().setParent(None) # Detach visually
        
        row, col = 0, 0
        for card in self.product_cards:
            match_category = (category == "All" or card.product_category == category)
            match_keyword = (keyword in card.product_name.lower())

            if match_category and match_keyword:
                self.scroll_layout.addWidget(card, row, col)
                col += 1
                if col == 4: # 4 Columns
                    col = 0
                    row += 1

    def select_method(self, btn):
        self.cash_btn.setChecked(False)
        self.card_btn.setChecked(False)
        self.ewallet_btn.setChecked(False)
        btn.setChecked(True)
        self.payment_method = btn.text()
        
        # Show/Hide card input based on selection
        if btn.text() == "Card":
            self.card_input.show()
        else:
            self.card_input.hide()