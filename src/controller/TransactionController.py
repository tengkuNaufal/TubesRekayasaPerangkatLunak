# controller/TransactionController.py
from datetime import datetime
from model.TransactionModel import Transaction, TransactionRepository
from model.ProductModel import Product, ProductRepository

class TransactionController:
    def __init__(self, view):
        self.view = view
        self.transaction_repo = TransactionRepository()
        self.product_repo = ProductRepository()

        # Initialize dummy products if database is empty
        if self.product_repo.countProducts() == 0:
            self.createProductDummyData()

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

        # If product already exists in order → increase quantity
        for item in self.view.order_items:
            if item["name"] == name:
                item["qty"] += 1
                item["qty_label"].setText(str(item["qty"]))
                self.view.update_totals()
                return 

        # Otherwise add new item to order
        self.view.append_order_item(name, price)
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
    # CONFIRM PAYMENT & SAVE TRANSACTION
    # ------------------------------------------------------------------
    def confirm_payment(self):
        if len(self.view.order_items) == 0:
            print("Order kosong!")
            return

        products = []
        total_payment = 0

        # Convert order items to productID list and calculate total
        for item in self.view.order_items:
            for i in range(item["qty"]):
                products.append(self.product_repo.getProductByName(item["name"]).productID)

            total_payment += item["price"] * item["qty"]

        # Create transaction record
        transaction = Transaction(
            transactionID=None,
            cashierID=1,
            memberID=None,
            listProduct=products,
            promoID=None,
            paymentMethod=self.view.payment_method,
            totalPayment=total_payment,
            date=datetime.now()
        )

        self.transaction_repo.insertTransaction(transaction)
        print("Transaksi berhasil disimpan!")

        # Reset order UI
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

    

        




