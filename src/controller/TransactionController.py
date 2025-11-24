# controller/TransactionController.py
from datetime import datetime
from src.model.TransactionModel import Transaction, TransactionRepository
from src.model.ProductModel import Product, ProductRepository
from src.model.PromoModel import Promo, DiscountPromo, BuyXGetYPromo, PromoRepository
from src.controller.ReceiptController import printTransaction
from src.view.TransactionView import TransactionView

class TransactionController:
    def __init__(self, view: TransactionView):
        self.view = view
        self.transactionRepo = TransactionRepository()
        self.productRepo = ProductRepository()
        self.promoRepo = PromoRepository()
        self.activeTransactionPromo = None
        self.orderItems = []
        self.total = 0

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

        # --- CONNECT SIGNALS ---
        self.view.clearAllBtn.clicked.connect(self.resetOrder)
        
        # Validasi Pembayaran (Real-time check)
        self.view.cashInput.textChanged.connect(self.validatePaymentStatus)
        self.view.cardInput.textChanged.connect(self.validatePaymentStatus)
        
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
        self.view.cashBtn.clicked.connect(lambda: self.selectMethod(self.view.cashBtn))
        self.view.cardBtn.clicked.connect(lambda: self.selectMethod(self.view.cardBtn))
        self.view.ewalletBtn.clicked.connect(lambda: self.selectMethod(self.view.ewalletBtn))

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
            self.view.productCards.append(card)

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
        if self.activeTransactionPromo == None:
            self.activeTransactionPromo = self.getApplicablePromo(product.productID)

        
        promo = self.activeTransactionPromo


        # ===========================
        # DISCOUNT PROMO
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
        for item in self.orderItems:
            if item["name"] == name:
                item["qty"] += 1

                # BUY X GET Y check
                if promo and promo.promoType == "buyXGetY" and promo.buyProductID == product.productID and promo.isValid():
                    bonus = promo.applyPromo(item["qty"])
                    item["freeQty"] = bonus
                self.view.updateQtyItem(item)
                self.updateTotals()
                return

        productPromo = self.getApplicablePromo(product.productID)
        itemData = {
            "name": name,
            "price": finalPrice,
            "qty": 1,
            "promo": productPromo,
            "freeQty": 0,
            "card": None
        }
        self.view.appendOrderItem(itemData)
        self.orderItems.append(itemData)
        
        # Validasi ulang saat item bertambah
        self.validatePaymentStatus()
                
        itemData["card"]["btnDel"].clicked.connect(lambda: self.deleteOrderItem(itemData))
        itemData["card"]["btnPlus"].clicked.connect(lambda: self.changeQty(itemData, 1))
        itemData["card"]["btnMinus"].clicked.connect(lambda: self.changeQty(itemData, -1))

        self.updateTotals()
        
    def changeQty(self, item, delta):
        newQty = item["qty"] + delta
        if newQty < 1: return 
        item["qty"] = newQty
        promo = self.getApplicablePromo(self.productRepo.getProductByName(item["name"]).productID)
        if promo and promo.promoType == "buyXGetY":
            bonus = promo.applyPromo(item["qty"])
            item["freeQty"] = bonus
        self.view.updateQtyItem(item)
        self.updateTotals()

    def deleteOrderItem(self, item):
        self.view.orderLayout.removeWidget(item["card"]["frame"])
        item["card"]["frame"].deleteLater()
        if item in self.orderItems: self.orderItems.remove(item)
        self.updateTransactionPromo()
        self.updateTotals()

    def resetOrder(self):
        for item in self.orderItems:
            self.view.resetOrder(item)
        self.orderItems.clear()
        self.activeTransactionPromo = None
        self.total = 0
        self.updateTotals()

    def updateTotals(self):
        self.total = 0
        for item in self.orderItems:
            qty = item["qty"] 
            freeQty = item["freeQty"]
            price = item["price"]
            promo = item["promo"]
            paidQty = qty - freeQty
            # if promo and promo.promoType == "buyXGetY" and promo.isValid():
            #     groupSize = promo.buyQty + promo.freeQty
            #     numGroups = qty // groupSize
            #     totalFreeItems = numGroups * promo.freeQty
            #     paidQty = qty - totalFreeItems
            
            rowTotal = price * paidQty
            item["card"]["lblTotalItem"].setText(f"Rp {rowTotal:,.0f}")
            self.total += rowTotal
            
        self.validatePaymentStatus()
        self.view.updateTotals(self.total)
         
    # ------------------------------------------------------------------
    # REMOVE PRODUCT FROM ORDER LIST
    # ------------------------------------------------------------------
    # def removeProductFromOrder(self, card):
    #     name = card.productName

    #     # Find and remove matching item
    #     for item in self.orderItems:
    #         if item["name"] == name:
    #             self.view.deleteOrderItem(item)
    #             break

    #     self.updateTransactionPromo()
    #     self.updateTotals()


    # ------------------------------------------------------------------
    # PAYMENT METHOD SELECTION
    # ------------------------------------------------------------------
    def selectMethod(self, btn):
        self.view.selectMethod(btn)  
        self.validatePaymentStatus()

    def validatePaymentStatus(self):
        self.view.changePaymentStatus(self.orderItems)
        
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
    # def calculateTotal(self):
        # subtotal = 0
        # promo = self.activeTransactionPromo

        # for item in self.orderItems:
        #     #
        #     # Ambil data segar dari ProductRepo untuk harga dasar yang valid
        #     product = self.productRepo.getProductByName(item["name"])
        #     basePrice = product.price
        #     qty = item["qty"]
            
        #     finalLinePrice = 0

        #     # Cek Promo DISCOUNT
        #     if promo and promo.promoType == "DISCOUNT" and \
        #        promo.targetProductID == product.productID and promo.isValid():
                
        #         discountedPrice = promo.applyPromo(basePrice)
        #         finalLinePrice = discountedPrice * qty

        #     # Cek Promo BUY X GET Y
        #     elif promo and promo.promoType == "buyXGetY" and \
        #          promo.buyProductID == product.productID and promo.isValid():
                
        #         # Hitung ulang jumlah barang gratis berdasarkan Qty sekarang
        #         freeQty = promo.applyPromo(qty)
        #         paidQty = qty - freeQty
        #         finalLinePrice = basePrice * paidQty
            
        #     # Harga Normal
        #     else:
        #         finalLinePrice = basePrice * qty

        #     subtotal += finalLinePrice

        # return self.total

    # ------------------------------------------------------------------
    # CONFIRM PAYMENT (Update)
    # ------------------------------------------------------------------
    def confirmPayment(self):
        if len(self.orderItems) == 0:
            print("Order kosong!")
            return

        # 1. Buat list product ID
        products = []
        for item in self.orderItems:
            product = self.productRepo.getProductByName(item["name"])
            for i in range(item["qty"]):
                products.append(product.productID)

        # 2. Hitung total (Panggil fungsi revisi di atas)
        totalPayment = self.total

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

        self.transactionRepo.insertTransaction(transaction)

        # Ambil transaksi terakhir
        latestTransaction = self.transactionRepo.getAll()[-1]

        # Cetak struk (Struk Controller sekarang sudah menghitung promo sendiri)
        printTransaction(latestTransaction, self.productRepo)
        
        print("Transaksi berhasil disimpan!")

        # Reset UI
        self.resetOrder()
        self.updateTotals()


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
        #Cek nama produk dari promo yang sedang aktif
        if not self.activeTransactionPromo:
            return
        if self.activeTransactionPromo.targetProductID:
            currentPromo = self.productRepo.getProductByID(self.activeTransactionPromo.targetProductID).name
        elif self.activeTransactionPromo.buyProductID:
            currentPromo = self.productRepo.getProductByID(self.activeTransactionPromo.buyProductID).name
        else:
            return
        
        #Cari apakah product masih ada di order
        for item in self.orderItems:
            if item["name"] == currentPromo:
                return
            
        #Jika produk tidak ditemukan, cari produk lain yang memiliki promo
        self.activeTransactionPromo = None
        for item in self.orderItems:
            activePromo = self.getApplicablePromo(self.productRepo.getProductByName(item["name"]).productID)
            if activePromo and activePromo.isValid():
                self.activeTransactionPromo = activePromo
                if activePromo.promoType == "DISCOUNT":
                    item["price"] = activePromo.applyPromo(item["price"])
                elif activePromo.promoType == "buyXGetY":
                    item["freeQty"] = activePromo.applyPromo(item["qty"])
                return

    def getDataForReport(self, start: datetime, end: datetime):
        return self.transactionRepo.getByDateRange(start, end)


    

        




