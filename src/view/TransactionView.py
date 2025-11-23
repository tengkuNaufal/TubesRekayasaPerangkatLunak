from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit,
    QScrollArea, QFrame, QGridLayout
)
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt

class TransactionView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cashync POS - Transaction View")
        self.setStyleSheet(self.styles())
        self.setMinimumSize(1200, 700)

        self.product_cards = []
        self.order_items = []
        self.payment_method = "Cash"

        main_layout = QHBoxLayout(self)


        # =============================== LEFT SIDE ===============================
        left_container = QVBoxLayout()

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Cari produk...")
        self.search_box.setObjectName("SearchBox")
        left_container.addWidget(self.search_box)

        # ================= CATEGORY BUTTONS (DYNAMIC) =================
        tab_row = QHBoxLayout()
        self.category_buttons = []
        self.category_buttons_layout = tab_row
        left_container.addLayout(tab_row)

        # Product Scroll Area
        scroll = QScrollArea(); scroll.setWidgetResizable(True)
        scroll_content = QWidget(); scroll_layout = QGridLayout(scroll_content)
        self.scroll_layout = scroll_layout
        
        for btn in self.category_buttons:
            btn.clicked.connect(lambda _, b=btn: self.filter_products(b.text()))


        scroll.setWidget(scroll_content)
        left_container.addWidget(scroll)

        main_layout.addLayout(left_container, 2)

        # =============================== RIGHT SIDE ===============================
        right_container = QVBoxLayout(); right_container.setSpacing(20)

        # Member Area
        member_box = QFrame(); member_layout = QVBoxLayout(member_box)
        self.member_label = QLabel("Member: Ashkar")
        self.member_label.setObjectName("MemberLabel")
        member_layout.addWidget(self.member_label)

        self.clear_member_btn = QPushButton("Clear")
        self.clear_member_btn.setObjectName("ClearBtn")
        member_layout.addWidget(self.clear_member_btn, alignment=Qt.AlignRight)
        right_container.addWidget(member_box)

        # Order Overview Title
        self.order_title = QLabel("Order Overview")
        self.order_title.setObjectName("OrderTitle")
        right_container.addWidget(self.order_title)

        # Order list scroll
        order_scroll = QScrollArea(); order_scroll.setWidgetResizable(True)
        self.order_content = QWidget(); self.order_layout = QVBoxLayout(self.order_content)
        order_scroll.setWidget(self.order_content)
        right_container.addWidget(order_scroll)

        # Subtotal
        self.subtotal_label = QLabel("Subtotal    Rp 0")
        self.subtotal_label.setObjectName("SubtotalLabel")
        right_container.addWidget(self.subtotal_label)

        # Total Box
        total_box = QFrame(); total_layout = QVBoxLayout(total_box)
        self.total_title = QLabel("Total Pembayaran"); total_layout.addWidget(self.total_title)
        self.total_amount_label = QLabel("Rp 0")
        self.total_amount_label.setObjectName("TotalAmount")
        total_layout.addWidget(self.total_amount_label)
        right_container.addWidget(total_box)

        # Payment buttons
        method_row = QHBoxLayout()
        self.cash_btn = QPushButton("Cash"); self.cash_btn.setObjectName("MethodBtn")
        self.card_btn = QPushButton("Card"); self.card_btn.setObjectName("MethodBtn")
        self.ewallet_btn = QPushButton("E-Wallet"); self.ewallet_btn.setObjectName("MethodBtn")
        self.cash_btn.setCheckable(True)
        self.card_btn.setCheckable(True)
        self.ewallet_btn.setCheckable(True)
        method_row.addWidget(self.cash_btn)
        method_row.addWidget(self.card_btn)
        method_row.addWidget(self.ewallet_btn)
        right_container.addLayout(method_row)

        # Confirm Payment
        self.confirm_btn = QPushButton("Konfirmasi Pembayaran")
        self.confirm_btn.setObjectName("ConfirmBtn")
        right_container.addWidget(self.confirm_btn)

        main_layout.addLayout(right_container, 1)

    # =============================== PRODUCT CARD COMP ===============================
    def create_product_card(self, name, price, img_file, category):
        card = QFrame(); card.setObjectName("ProductCard")
        card.product_name = name; card.product_price = price; card.product_category = category

        layout = QVBoxLayout(card)
        pic = QLabel(); pic.setFixedHeight(120)

        pix = QPixmap(img_file)
        if not pix.isNull():
            pic.setPixmap(pix.scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))

        layout.addWidget(pic)
        layout.addWidget(QLabel(name))
        layout.addWidget(QLabel(f"Rp {price:,.0f}"))
        return card

    # =============================== ORDER ITEM ===============================
    def append_order_item(self, name, price, product_promo=None):
        row = QFrame()
        layout = QHBoxLayout(row)

        qty_label = QLabel("1")
        del_btn = QPushButton("X")

        # Tampilkan harga tergantung promo
        if product_promo and product_promo.promoType == "DISCOUNT" and product_promo.isValid():
            price_label = QLabel(f"Rp {price:,.0f} (diskon {product_promo.discountType} {product_promo.discountValue})")
        elif product_promo and product_promo.promoType == "BUY_X_GET_Y" and product_promo.isValid():
            price_label = QLabel(f"Rp {price:,.0f} (beli {product_promo.buyQty} gratis {product_promo.freeQty})")
        else:
            price_label = QLabel(f"Rp {price:,.0f}")

        item = {
            "frame": row,
            "name": name,
            "price": price,
            "qty": 1,
            "qty_label": qty_label,
            "promo": product_promo,
            "free_qty": 0,
            "price_label": price_label
        }

        self.order_items.append(item)

        del_btn.clicked.connect(lambda _, it=item: self.delete_order_item(it))

        layout.addWidget(QLabel(name))
        layout.addWidget(price_label)
        layout.addWidget(qty_label)
        layout.addWidget(del_btn)

        self.order_layout.addWidget(row)


    def reset_order(self):
        for item in self.order_items:
            item["frame"].deleteLater()
        self.order_items.clear()

    def delete_order_item(self, item):
        self.order_layout.removeWidget(item["frame"])
        item["frame"].setParent(None)
        self.order_items.remove(item)
        self.update_totals()

    def select_category(self, category):
        for btn in self.category_buttons:
            if btn.text() == category:
                btn.setChecked(True)
            else:
                btn.setChecked(False)

    def select_method(self, btn):
        self.cash_btn.setChecked(False)
        self.card_btn.setChecked(False)
        self.ewallet_btn.setChecked(False)
        btn.setChecked(True)
    
    def update_totals(self):
        subtotal = 0

        for item in self.order_items:
            qty = item["qty"]
            
            # Gunakan langsung final price yang sudah dihitung di Controller
            price = item["price"]

            # ===============================
            # 1. BUY X GET Y PROMO
            # ===============================
            promo = item.get("promo")
            if promo and promo.promoType == "BUY_X_GET_Y" and promo.isValid():
                free_qty = item.get("free_qty", 0)
                qty_paid = qty - free_qty
            else:
                qty_paid = qty

            if qty_paid < 0:
                qty_paid = 0

            # ===============================
            # 2. Hitung subtotal item
            # ===============================
            subtotal += price * qty_paid

        # ===============================
        # 3. Tampilkan ke UI
        # ===============================
        self.subtotal_label.setText(f"Subtotal    Rp {subtotal:,.0f}")
        self.total_amount_label.setText(f"Rp {subtotal:,.0f}")


    def filter_products(self, category):
        for i in reversed(range(self.scroll_layout.count())):
            widget = self.scroll_layout.itemAt(i).widget()
            if widget:
                self.scroll_layout.removeWidget(widget)
                widget.setParent(None)
        row, col = 0, 0
        for card in self.product_cards:
            if category == "All" or card.product_category == category:
                self.scroll_layout.addWidget(card, row, col)

                col += 1
                if col == 4:
                    col = 0
                    row += 1
    
    def create_category_button(self, label):
        btn = QPushButton(label)
        btn.setObjectName("CategoryBtn")
        btn.setCheckable(True)
        return btn

    def filter_products_advanced(self, category, keyword):
        # Clear grid layout
        for i in reversed(range(self.scroll_layout.count())):
            widget = self.scroll_layout.itemAt(i).widget()
            if widget:
                self.scroll_layout.removeWidget(widget)
                widget.setParent(None)

        row, col = 0, 0

        for card in self.product_cards:
            match_category = (category == "All" or card.product_category == category)
            match_keyword = (keyword in card.product_name.lower())

            if match_category and match_keyword:
                self.scroll_layout.addWidget(card, row, col)
                col += 1
                if col == 4:
                    col = 0
                    row += 1
    


    # =============================== CSS ===============================
    def styles(self):
        return """
        #SearchBox { padding: 10px; border-radius: 8px; border: 1px solid #ccc; }
        #CategoryBtn { padding: 8px 20px; border-radius: 15px; background: #F3F3F3; }
        #CategoryBtn:hover { background: #DDDCDC; }
        #CategoryBtn:checked { background-color: #DDDCDC; }
        #ProductCard { border: 1px solid #ddd; border-radius: 10px; padding: 10px; }
        #ProductName { font-size: 16px; font-weight: bold; }
        #ProductPrice { color: #0A7F1F; font-weight: bold; }
        #MemberLabel { background: #0A7F1F; color: white; padding: 12px; border-radius: 10px; }
        #SubtotalLabel { font-size: 18px; font-weight: bold; color: #0A7F1F; }
        #TotalAmount { font-size: 24px; font-weight: bold; color: white; background:#0A7F1F; padding:10px; border-radius:12px; }
        #MethodBtn { background:#EEE6C4; padding: 12px; border-radius: 10px; }
        #ConfirmBtn { background: #0A7F1F; color:white; padding:12px; border-radius:10px; font-size:16px; }
        #MethodBtn:checked {background-color: #2E7031;}
        #MethodBtn:hover {background-color: #45A049;}
        """