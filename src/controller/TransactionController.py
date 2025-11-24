# controller/TransactionController.py
from datetime import datetime
from PyQt5.QtWidgets import QMessageBox
from src.model.TransactionModel import Transaction, TransactionRepository
from src.model.ProductModel import Product, ProductRepository
from src.model.PromoModel import Promo, DiscountPromo, BuyXGetYPromo, PromoRepository
from src.model.MemberModel import Member, MemberRepository
from src.view.MemberView import MemberFormDialog
from src.controller.ReceiptController import printTransaction
from src.view.TransactionView import TransactionView

class TransactionController:
    def __init__(self, view: TransactionView):
        self.view = view
        self.transactionRepo = TransactionRepository()
        self.productRepo = ProductRepository()
        self.promoRepo = PromoRepository()
        
        # --- Init Member Logic ---
        self.memberRepo = MemberRepository()
        self.currentMember = None
        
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
        
        # Connect Member UI
        self.connectMemberUI()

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
        # Payment method selection
        self.view.cashBtn.clicked.connect(lambda: self.selectMethod(self.view.cashBtn))
        self.view.cardBtn.clicked.connect(lambda: self.selectMethod(self.view.cardBtn))
        self.view.ewalletBtn.clicked.connect(lambda: self.selectMethod(self.view.ewalletBtn))

        # Confirm payment button
        self.view.confirmBtn.clicked.connect(self.confirmPayment)

    def connectMemberUI(self):
        # 1. Search Member (saat tekan Enter di kotak input)
        self.view.memberInput.returnPressed.connect(self.handleSearchMember)
        
        # 2. Add Member (Tombol +)
        self.view.btnAddMember.clicked.connect(self.handleOpenMemberForm)
        
        # 3. Clear Member (Tombol X)
        self.view.btnRemoveMember.clicked.connect(self.handleClearMember)

    # ------------------------------------------------------------------
    # MEMBER LOGIC
    # ------------------------------------------------------------------
    def handleSearchMember(self):
        keyword = self.view.memberInput.text().strip()
        if not keyword:
            return

        # 1. Get potential matches from Repo (Repo likely does a partial search)
        results = self.memberRepo.searchMembers(keyword)
        
        found_member = None

        # 2. FILTER: Loop through results to find an EXACT match
        if results:
            for member in results:
                # Check if phone matches exactly OR name matches exactly (case-insensitive)
                # str(member.phoneNumber) ensures we compare strings
                if str(member.phoneNumber) == keyword or member.name.lower() == keyword.lower():
                    found_member = member
                    break # Stop looking once found

        # 3. Handle result
        if found_member:
            self.setMember(found_member)
            self.view.memberInput.clear()
        else:
            # Clear current member if search fails (optional, depending on preference)
            # self.handleClearMember() 
            QMessageBox.warning(self.view, "Tidak Ditemukan", 
                              "Member tidak ditemukan.\nCek kembali nomor telepon atau tambah member baru.")

    def handleOpenMemberForm(self):
        """Membuka dialog tambah member (Reuse class dari MemberView)"""
        dialog = MemberFormDialog(self.view)
        
        # Jika user sudah ketik angka, masukkan otomatis ke field phone
        currentInput = self.view.memberInput.text()
        if currentInput.isdigit():
            dialog.inpPhone.setText(currentInput)
            
        if dialog.exec_(): # Jika user klik Save
            data = dialog.getData()
            
            # 1. Validasi Input Kosong
            if not data['name'] or not data['phoneNumber']:
                QMessageBox.warning(self.view, "Gagal", "Nama dan No HP wajib diisi!")
                return

            # 2. Validasi Nomor HP Harus Angka [NEW IMPLEMENTATION]
            # .isdigit() mengembalikan True hanya jika string berisi angka 0-9
            if not data['phoneNumber'].isdigit():
                QMessageBox.warning(self.view, "Validasi Gagal", "Nomor HP harus berupa angka saja (tanpa spasi/simbol)!")
                return

            # Buat Objek Member Baru
            new_member = Member(
                name=data['name'],
                phoneNumber=data['phoneNumber'],
                point=data['point']
            )

            # Simpan ke Database
            self.memberRepo.createMember(new_member)
            
            # Cari balik untuk mendapatkan ID yang baru digenerate
            saved_members = self.memberRepo.searchMembers(data['phoneNumber'])
            if saved_members:
                self.setMember(saved_members[0])
                QMessageBox.information(self.view, "Sukses", f"Member {data['name']} berhasil ditambahkan!")

    def setMember(self, member):
        """Set active member di controller & update UI"""
        self.currentMember = member
        
        # Update Labels
        self.view.lblMemberName.setText(member.name)
        self.view.lblMemberPoint.setText(f"Points: {member.point}")
        
        # Switch View Stack ke Index 1 (Display Mode)
        self.view.memberStack.setCurrentIndex(1)

    def handleClearMember(self):
        """Reset member state"""
        self.currentMember = None
        
        # Switch View Stack ke Index 0 (Input Mode)
        self.view.memberStack.setCurrentIndex(0)
        self.view.memberInput.setFocus()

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
        
        # Connect delete/change qty buttons
        itemData["card"]["btnDel"].clicked.connect(lambda: self.deleteOrderItem(itemData))
        itemData["card"]["btnPlus"].clicked.connect(lambda: self.changeQty(itemData, 1))
        itemData["card"]["btnMinus"].clicked.connect(lambda: self.changeQty(itemData, -1))

        self.updateTotals()
        
    def changeQty(self, item, delta):
        newQty = item["qty"] + delta
        if newQty < 1: return 
        item["qty"] = newQty
        
        # Update Logic Buy X Get Y jika Qty berubah
        promo = item["promo"]
        if promo and promo.promoType == "buyXGetY" and promo.isValid():
             item["freeQty"] = promo.applyPromo(item["qty"])
             
        item["card"]["qtyLabel"].setText(str(newQty))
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
        # [FIX] Reset total ke 0 sebelum melakukan loop perhitungan
        calculated_total = 0
        
        for item in self.orderItems:
            qty = item["qty"] 
            freeQty = item["freeQty"]
            price = item["price"]
            
            # Hitung Qty yang harus dibayar (Total Qty - Qty Gratis)
            paidQty = qty - freeQty
            
            # Hitung Subtotal Item
            rowTotal = price * paidQty
            
            # Update UI per Item
            item["card"]["lblTotalItem"].setText(f"Rp {rowTotal:,.0f}")
            
            # Akumulasi ke total sementara
            calculated_total += rowTotal
            
        # Update variabel global total dengan hasil perhitungan baru
        self.total = calculated_total
        
        # Update UI Total & Validasi Kembalian
        self.view.updateTotals(self.total)
        self.validatePaymentStatus()

    # ------------------------------------------------------------------
    # PAYMENT METHOD & VALIDATION
    # ------------------------------------------------------------------
    def selectMethod(self, btn):
        self.view.selectMethod(btn)  
        self.validatePaymentStatus()

    def validatePaymentStatus(self):
        # Memanggil logika visual di View untuk mengecek cash vs total
        self.view.changePaymentStatus(self.orderItems)
        
    def selectPayment(self, method):
        self.view.paymentMethod = method

    # ------------------------------------------------------------------
    # CONFIRM PAYMENT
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

        # 2. Ambil total pembayaran
        totalPayment = self.total

        # 3. Simpan transaksi
        transaction = Transaction(
            transactionID=None,
            cashierID=1,
            # INTEGRASI MEMBER
            memberID=self.currentMember.id if self.currentMember else None,
            listProduct=products,
            promoID=self.activeTransactionPromo.promoID if self.activeTransactionPromo else None,
            paymentMethod=self.view.paymentMethod,
            totalPayment=totalPayment,
            date=datetime.now()
        )
        
        # LOGIC POINT: Jika ada member, tambah poin
        if self.currentMember:
            newPoints = int(5 * totalPayment / 100) # Contoh: 5 poin per 100 rupiah
            self.currentMember.point += newPoints
            self.memberRepo.updateMember(self.currentMember)

        self.activeTransactionPromo = None
        self.transactionRepo.insertTransaction(transaction)

        # Ambil transaksi terakhir & Cetak Struk
        latestTransaction = self.transactionRepo.getAll()[-1]
        printTransaction(latestTransaction, self.productRepo)
        
        print("Transaksi berhasil disimpan!")

        # Reset UI
        self.resetOrder()
        self.updateTotals()
        self.handleClearMember()

    # ------------------------------------------------------------------
    # OTHER UTILS
    # ------------------------------------------------------------------
    def loadExistingOrders(self):
        pass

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
        self.view.categoryButtons.clear()
        btnAll = self.view.createCategoryButton("All")
        btnAll.clicked.connect(lambda _, c="All": self.filterProductsAndSelect(c))
        self.view.categoryButtons.append(btnAll)
        self.view.categoryButtonsLayout.addWidget(btnAll)

        categories = sorted({p.category for p in self.productRepo.getAllProducts()})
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
        for btn in self.view.categoryButtons:
            if btn.isChecked():
                selectedCategory = btn.text()
                break
        self.view.filterProductsAdvanced(selectedCategory, keyword)

    def createPromoDummyData(self):
        promoRepo = PromoRepository()
        promo1 = DiscountPromo(None, "Diskon 20% Minuman", "2025-11-01", "2025-12-31", 1, "PERCENT", 20.0, 2)
        promo2 = BuyXGetYPromo(None, "Beli 2 Gratis 1 Croissant", "2025-11-01", "2025-12-31", 1, 2, 1, 4, 4)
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
        if not self.activeTransactionPromo: return
        if self.activeTransactionPromo.targetProductID:
            currentPromo = self.productRepo.getProductByID(self.activeTransactionPromo.targetProductID).name
        elif self.activeTransactionPromo.buyProductID:
            currentPromo = self.productRepo.getProductByID(self.activeTransactionPromo.buyProductID).name
        else:
            return
        
        for item in self.orderItems:
            if item["name"] == currentPromo:
                return
            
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