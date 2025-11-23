# controller/TransactionController.py
from datetime import datetime
from src.model.TransactionModel import Transaction, TransactionRepository
from src.model.ProductModel import Product, ProductRepository
from src.model.PromoModel import Promo, DiscountPromo, BuyXGetYPromo, PromoRepository
from src.controller.ReceiptController import print_transaction

class TransactionController:
    def __init__(self, view):
        self.view = view
        self.transaction_repo = TransactionRepository()
        self.product_repo = ProductRepository()
        self.promo_repo = PromoRepository()
        self.active_transaction_promo = None

        # Initialize dummy products if database is empty
        if self.product_repo.countProducts() == 0:
            self.createProductDummyData()

        if self.promo_repo.countPromos() == 0:
            self.createPromoDummyData()

        # Setup UI bindings and load data
        
        self.load_products()
        self.load_categories()
        self.connect_ui()
        self.view.search_box.textChanged.connect(self.apply_filter)
        self.load_existing_orders()

        # Default category state
        self.view.select_category("All")
        self.view.filter_products("All")

    # ------------------------------------------------------------------
    # CONNECT UI EVENTS
    # ------------------------------------------------------------------
    def connect_ui(self):
        # Member section
        self.view.clear_member_btn.clicked.connect(self.clear_member)

        # Payment method selection
        self.view.cash_btn.clicked.connect(lambda: self.view.select_method(self.view.cash_btn))
        self.view.card_btn.clicked.connect(lambda: self.view.select_method(self.view.card_btn))
        self.view.ewallet_btn.clicked.connect(lambda: self.view.select_method(self.view.ewallet_btn))

        # Confirm payment button
        self.view.confirm_btn.clicked.connect(self.confirm_payment)

    # ------------------------------------------------------------------
    # LOAD PRODUCTS INTO GRID
    # ------------------------------------------------------------------
    def load_products(self):
        row, col = 0, 0

        for product in self.product_repo.getAllProducts():
            # Create product card
            card = self.view.create_product_card(product.name, product.price, product.imgPath, product.category)

            # Attach click event
            card.mousePressEvent = lambda e, c=card: self.add_product_to_order(c)

            # Store reference
            self.view.product_cards.append(card)

            # Display card in grid layout
            self.view.scroll_layout.addWidget(card, row, col)

            col += 1
            if col == 4:
                col = 0
                row += 1

    # ------------------------------------------------------------------
    # ADD PRODUCT TO ORDER LIST
    # ------------------------------------------------------------------
    def add_product_to_order(self, card):
        name = card.product_name
        price = card.product_price
        product = self.product_repo.getProductByName(name)

        # Jika belum ada promo transaksi, cek apakah produk pertama punya promo
        if len(self.view.order_items) == 0:
            self.active_transaction_promo = self.getApplicablePromo(product.productID)

        
        promo = self.active_transaction_promo


        # ===========================
        # 1. DISCOUNT PROMO
        # ===========================
        if promo and promo.promoType == "DISCOUNT" and \
            promo.targetProductID == product.productID and \
            promo.isValid():
            final_price = promo.applyPromo(price)
        else:
            final_price = price


        # ===========================
        # Jika item sudah ada → tambah qty
        # ===========================
        for item in self.view.order_items:
            if item["name"] == name:
                item["qty"] += 1

                # BUY X GET Y check
                if promo and promo.promoType == "BUY_X_GET_Y" and promo.buyProductID == product.productID and promo.isValid():
                    bonus = promo.applyPromo(item["qty"])
                    item["free_qty"] = bonus


                item["qty_label"].setText(str(item["qty"]))
                self.view.update_totals()
                return

        product_promo = self.getApplicablePromo(product.productID)
        self.view.append_order_item(name, final_price, product_promo)

        self.view.update_totals()


    # ------------------------------------------------------------------
    # REMOVE PRODUCT FROM ORDER LIST
    # ------------------------------------------------------------------
    def remove_product_from_order(self, card):
        name = card.product_name

        # Find and remove matching item
        for item in self.view.order_items:
            if item["name"] == name:
                self.view.delete_order_item(item)
                break

        self.update_transaction_promo()
        self.view.update_totals()


    # ------------------------------------------------------------------
    # PAYMENT METHOD SELECTION
    # ------------------------------------------------------------------
    def select_payment(self, method):
        self.view.payment_method = method

    # ------------------------------------------------------------------
    # CLEAR MEMBER DATA
    # ------------------------------------------------------------------
    def clear_member(self):
        self.view.member_label.setText("Member: -")

    # ------------------------------------------------------------------
    # CALCULATE TOTAL LOGIC
    # ------------------------------------------------------------------
    def calculate_total(self):
        subtotal = 0
        promo = self.active_transaction_promo

        for item in self.view.order_items:
            # Ambil data segar dari ProductRepo untuk harga dasar yang valid
            product = self.product_repo.getProductByName(item["name"])
            base_price = product.price
            qty = item["qty"]
            
            final_line_price = 0

            # Cek Promo DISCOUNT
            if promo and promo.promoType == "DISCOUNT" and \
               promo.targetProductID == product.productID and promo.isValid():
                
                discounted_price = promo.applyPromo(base_price)
                final_line_price = discounted_price * qty

            # Cek Promo BUY X GET Y
            elif promo and promo.promoType == "BUY_X_GET_Y" and \
                 promo.buyProductID == product.productID and promo.isValid():
                
                # Hitung ulang jumlah barang gratis berdasarkan Qty sekarang
                free_qty = promo.applyPromo(qty)
                paid_qty = qty - free_qty
                final_line_price = base_price * paid_qty
            
            # Harga Normal
            else:
                final_line_price = base_price * qty

            subtotal += final_line_price

        return subtotal

    # ------------------------------------------------------------------
    # CONFIRM PAYMENT (Update)
    # ------------------------------------------------------------------
    def confirm_payment(self):
        if len(self.view.order_items) == 0:
            print("Order kosong!")
            return

        # 1. Buat list product ID
        products = []
        for item in self.view.order_items:
            product = self.product_repo.getProductByName(item["name"])
            for i in range(item["qty"]):
                products.append(product.productID)

        # 2. Hitung total (Panggil fungsi revisi di atas)
        total_payment = self.calculate_total()

        # 3. Simpan transaksi
        transaction = Transaction(
            transactionID=None,
            cashierID=1,
            memberID=None,
            listProduct=products,
            promoID=self.active_transaction_promo.promoID if self.active_transaction_promo else None,
            paymentMethod=self.view.payment_method,
            totalPayment=total_payment,
            date=datetime.now()
        )

        self.active_transaction_promo = None
        self.transaction_repo.insertTransaction(transaction)

        # Ambil transaksi terakhir
        latest_transaction = self.transaction_repo.getAll()[-1]

        # Cetak struk (Struk Controller sekarang sudah menghitung promo sendiri)
        print_transaction(latest_transaction, self.product_repo)
        
        print("Transaksi berhasil disimpan!")

        # Reset UI
        self.view.reset_order()
        self.view.update_totals()


    # ------------------------------------------------------------------
    # LOAD PREVIOUS TRANSACTIONS (OPTIONAL)
    # ------------------------------------------------------------------
    def load_existing_orders(self):
        pass

    # ------------------------------------------------------------------
    # INSERT DEMO PRODUCTS
    # ------------------------------------------------------------------
    def createProductDummyData(self):
        products = [
            Product(None, "Espresso", "Minuman", 20000, 50, "img/Pokeball.webp"),
            Product(None, "Cappuccino", "Minuman", 25000, 40, "img/Pokeball.webp"),
            Product(None, "Latte", "Minuman", 30000, 30, "img/Pokeball.webp"),
            Product(None, "Cheesecake", "Dessert", 40000, 20, "img/Pokeball.webp"),
            Product(None, "Croissant", "Pastry", 15000, 60, "img/Pokeball.webp"),
            Product(None, "Sandwich", "Food", 35000, 25, "img/Pokeball.webp"),
        ]

        for product in products:
            self.product_repo.createProduct(product)
    
    def load_categories(self):
        # clear existing buttons except 'All'
        self.view.category_buttons.clear()

        # --- Button "All" ---
        btn_all = self.view.create_category_button("All")
        btn_all.clicked.connect(lambda _, c="All": self.filter_products_and_select(c))
        self.view.category_buttons.append(btn_all)
        self.view.category_buttons_layout.addWidget(btn_all)

        # unique categories dari ALL products
        categories = sorted({p.category for p in self.product_repo.getAllProducts()})

        # --- dynamic category buttons ---
        for category in categories:
            btn = self.view.create_category_button(category)
            btn.clicked.connect(lambda _, c=category: self.filter_products_and_select(c))

            self.view.category_buttons.append(btn)
            self.view.category_buttons_layout.addWidget(btn)

    def filter_products_and_select(self, category):
        self.view.select_category(category)
        self.view.filter_products(category)

    def apply_filter(self):
        keyword = self.view.search_box.text().lower()
        selected_category = None

        # Cari kategori yang sedang aktif (checked)
        for btn in self.view.category_buttons:
            if btn.isChecked():
                selected_category = btn.text()
                break

        # Render ulang produk
        self.view.filter_products_advanced(selected_category, keyword)

    def createPromoDummyData(self):
        promo_repo = PromoRepository()

        promo1 = DiscountPromo(
            promoID=None,
            name="Diskon 20% Minuman",
            startDate="2025-11-01",
            endDate="2025-12-31",
            isActive=1,
            discountType="PERCENT",
            discountValue=20.0,
            targetProductID= 2
        )

        promo2 = BuyXGetYPromo(
            promoID=None,
            name="Beli 2 Gratis 1 Croissant",
            startDate="2025-11-01",
            endDate="2025-12-31",
            isActive=1,
            buyQty=2,
            freeQty=1,
            buyProductID=4,
            freeProductID=4
        )

        promo_repo.createPromo(promo1)
        promo_repo.createPromo(promo2)

    def getApplicablePromo(self, productID):
        promos = self.promo_repo.getAllPromos()
        for promo in promos:
            if promo.promoType == "DISCOUNT" and promo.targetProductID == productID:
                return promo
            if promo.promoType == "BUY_X_GET_Y" and promo.buyProductID == productID:
                return promo
        return None

    def update_transaction_promo(self):
        """Promo harus mengikuti item pertama dalam order overview"""
        if len(self.view.order_items) == 0:
            self.active_transaction_promo = None
            return

        first_item = self.view.order_items[0]
        product = self.product_repo.getProductByName(first_item["name"])
        self.active_transaction_promo = self.getApplicablePromo(product.productID)


    

        




