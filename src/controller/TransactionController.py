# controller/TransactionController.py
from datetime import datetime
from src.model.TransactionModel import Transaction, TransactionRepository
from src.model.ProductModel import Product, ProductRepository
from src.model.PromoModel import Promo, DiscountPromo, BuyXGetYPromo, PromoRepository
from src.controller.ReceiptController import print_transaction

class TransactionController:
    def __init__(self, view):
        self.view = view
        self.transactionRepo = TransactionRepository()
        self.productRepo = ProductRepository()
        self.promoRepo = PromoRepository()
        self.activeTransactionPromo = None

        # Initialize dummy products if database is empty
        if self.productRepo.countProducts() == 0:
            self.createProductDummyData()

        if self.promoRepo.countPromos() == 0:
            self.createPromoDummyData()

        # Setup UI bindings and load data
        
        self.loadProducts()
        self.loadCategories()
        self.connectUI()
        self.view.searchBox.textChanged.connect(self.applyFilter)
        self.loadExistingOrders()

        # Default category state
        self.view.selectCategory("All")
        self.view.filterProducts("All")

    # ------------------------------------------------------------------
    # CONNECT UI EVENTS
    # ------------------------------------------------------------------
    def connectUI(self):
        # Member section
        self.view.clearMemberBtn.clicked.connect(self.clearMember)

        # Payment method selection
        self.view.cashBtn.clicked.connect(lambda: self.view.selectMethod(self.view.cashBtn))
        self.view.cardBtn.clicked.connect(lambda: self.view.selectMethod(self.view.cardBtn))
        self.view.ewalletBtn.clicked.connect(lambda: self.view.selectMethod(self.view.ewalletBtn))

        # Confirm payment button
        self.view.confirmBtn.clicked.connect(self.confirmPayment)

    # ------------------------------------------------------------------
    # LOAD PRODUCTS INTO GRID
    # ------------------------------------------------------------------
    def loadProducts(self):
        row, col = 0, 0

        for product in self.productRepo.getAllProducts():
            # Create product card
            card = self.view.createProductCard(product.name, product.price, product.imgPath, product.category)

            # Attach click event
            card.mousePressEvent = lambda e, c=card: self.addProductToOrder(c)

            # Store reference
            self.view.productCard.append(card)

            # Display card in grid layout
            self.view.scrollLayout.addWidget(card, row, col)

            col += 1
            if col == 4:
                col = 0
                row += 1

    # ------------------------------------------------------------------
    # ADD PRODUCT TO ORDER LIST
    # ------------------------------------------------------------------
    def addProductToOrder(self, card):
        name = card.productName
        price = card.productPrice
        product = self.productRepo.getProductByName(name)

        # Jika belum ada promo transaksi, cek apakah produk pertama punya promo
        if len(self.view.orderItems) == 0:
            self.activeTransactionPromo = self.getApplicablePromo(product.productID)

        
        promo = self.activeTransactionPromo


        # ===========================
        # 1. DISCOUNT PROMO
        # ===========================
        if promo and promo.promoType == "DISCOUNT" and \
            promo.targetProductID == product.productID and \
            promo.isValid():
            finalPrice = promo.applyPromo(price)
        else:
            finalPrice = price


        # ===========================
        # Jika item sudah ada → tambah qty
        # ===========================
        for item in self.view.orderItems:
            if item["name"] == name:
                item["qty"] += 1

                # BUY X GET Y check
                if promo and promo.promoType == "buyXGetY" and promo.buyProductID == product.productID and promo.isValid():
                    bonus = promo.applyPromo(item["qty"])
                    item["freeQty"] = bonus


                item["qtyLabel"].setText(str(item["qty"]))
                self.view.updateTotals()
                return

        productPromo = self.getApplicablePromo(product.productID)
        self.view.appendOrderItem(name, finalPrice, productPromo)

        self.view.updateTotals()


    # ------------------------------------------------------------------
    # REMOVE PRODUCT FROM ORDER LIST
    # ------------------------------------------------------------------
    def removeProductFromOrder(self, card):
        name = card.productName

        # Find and remove matching item
        for item in self.view.orderItems:
            if item["name"] == name:
                self.view.deleteOrderItem(item)
                break

        self.updateTransactionPromo()
        self.view.updateTotals()


    # ------------------------------------------------------------------
    # PAYMENT METHOD SELECTION
    # ------------------------------------------------------------------
    def selectPayment(self, method):
        self.view.paymentMethod = method

    # ------------------------------------------------------------------
    # CLEAR MEMBER DATA
    # ------------------------------------------------------------------
    def clearMember(self):
        self.view.memberLabel.setText("Member: -")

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
    def confirmPayment(self):
        if len(self.view.orderItems) == 0:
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
            promoID=self.activeTransactionPromo.promoID if self.activeTransactionPromo else None,
            paymentMethod=self.view.paymentMethod,
            totalPayment=totalPayment,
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
    def loadExistingOrders(self):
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
            self.productRepo.createProduct(product)
    
    def loadCategories(self):
        # clear existing buttons except 'All'
        self.view.categoryButtons.clear()

        # --- Button "All" ---
        btnAll = self.view.createCategoryButton("All")
        btnAll.clicked.connect(lambda _, c="All": self.filterProductsAndSelect(c))
        self.view.categoryButtons.append(btnAll)
        self.view.categoryButtonsLayout.addWidget(btnAll)

        # unique categories dari ALL products
        categories = sorted({p.category for p in self.productRepo.getAllProducts()})

        # --- dynamic category buttons ---
        for category in categories:
            btn = self.view.createCategoryButton(category)
            btn.clicked.connect(lambda _, c=category: self.filterProductsAndSelect(c))

            self.view.categoryButtons.append(btn)
            self.view.categoryButtonsLayout.addWidget(btn)

    def filterProductsAndSelect(self, category):
        self.view.selectCategory(category)
        self.view.filterProducts(category)

    def applyFilter(self):
        keyword = self.view.searchBox.text().lower()
        selectedCategory = None

        # Cari kategori yang sedang aktif (checked)
        for btn in self.view.categoryButtons:
            if btn.isChecked():
                selectedCategory = btn.text()
                break

        # Render ulang produk
        self.view.filterProductsAdvanced(selectedCategory, keyword)

    def createPromoDummyData(self):
        promoRepo = PromoRepository()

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

        promoRepo.createPromo(promo1)
        promoRepo.createPromo(promo2)

    def getApplicablePromo(self, productID):
        promos = self.promoRepo.getAllPromos()
        for promo in promos:
            if promo.promoType == "DISCOUNT" and promo.targetProductID == productID:
                return promo
            if promo.promoType == "buyXGetY" and promo.buyProductID == productID:
                return promo
        return None

    def updateTransactionPromo(self):
        """Promo harus mengikuti item pertama dalam order overview"""
        if len(self.view.orderItems) == 0:
            self.activeTransactionPromo = None
            return

        firstItem = self.view.orderItems[0]
        product = self.productRepo.getProductByName(firstItem["name"])
        self.activeTransactionPromo = self.getApplicablePromo(product.productID)

    def getDataForReport(self, start: datetime, end: datetime):
        return self.transactionRepo.getByDateRange(start, end)


    

        




