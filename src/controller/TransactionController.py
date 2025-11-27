# controller/TransactionController.py
from datetime import datetime
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtWidgets import QMessageBox
from src.model.TransactionModel import Transaction, TransactionRepository
from src.model.ProductModel import Product, ProductRepository
from src.model.PromoModel import Promo, DiscountPromo, BuyXGetYPromo, PromoRepository
from src.model.MemberModel import Member, MemberRepository
from src.view.MemberView import MemberFormDialog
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
        self.getFreeName = None
        self.getFreeQty = 0

        # Initialize dummy products if database is empty
        if self.productRepo.countProducts() == 0:
            self.createProductDummyData()

        if self.promoRepo.countPromos() == 0:
            self.createPromoDummyData()

        # Setup UI bindings and load data
        self.loadProducts()
        self.loadCategories()
        self.connectUI()
        self.connectMemberUI()

        self.view.searchBox.textChanged.connect(self.applyFilter)
        self.loadExistingOrders()

        self.view.clearAllBtn.clicked.connect(self.resetOrder)
        self.view.cashInput.textChanged.connect(self.validatePaymentStatus)
        self.view.cardInput.textChanged.connect(self.validatePaymentStatus)
        
        self.view.selectCategory("All")
        self.view.filterProducts("All")
        self.view.filterProductsAdvanced("All", "")

    def connectUI(self):
        self.view.cashBtn.clicked.connect(lambda: self.selectMethod(self.view.cashBtn))
        self.view.cardBtn.clicked.connect(lambda: self.selectMethod(self.view.cardBtn))
        self.view.ewalletBtn.clicked.connect(lambda: self.selectMethod(self.view.ewalletBtn))
        self.view.confirmBtn.clicked.connect(self.confirmPayment)

    def connectMemberUI(self):
        self.view.memberInput.returnPressed.connect(self.handleSearchMember)
        self.view.btnAddMember.clicked.connect(self.handleOpenMemberForm)
        self.view.btnRemoveMember.clicked.connect(self.handleClearMember)

    def handleSearchMember(self):
        keyword = self.view.memberInput.text().strip()
        if not keyword: return
        results = self.memberRepo.searchMembers(keyword)
        if results:
            self.setMember(results[0])
            self.view.memberInput.clear()
        else:
            QMessageBox.warning(self.view, "Tidak Ditemukan", "Member tidak ditemukan. Silakan tambah member baru.")

    def handleOpenMemberForm(self):
        dialog = MemberFormDialog(self.view)
        currentInput = self.view.memberInput.text()
        if currentInput.isdigit(): dialog.inpPhone.setText(currentInput)
        if dialog.exec_():
            data = dialog.getData()
            if not data['name'] or not data['phoneNumber']:
                QMessageBox.warning(self.view, "Gagal", "Nama dan No HP wajib diisi!")
                return
            if not data['phoneNumber'].isdigit():
                QMessageBox.warning(self.view, "Validasi Gagal", "Nomor HP harus berupa angka saja!")
                return
            if self.memberRepo.checkPhoneNumberExist(data['phoneNumber']):
                QMessageBox.warning(self.view, "Invalid Data", "Nomor Telepon Sudah Terdaftar!")
                return
            new_member = Member(name=data['name'], phoneNumber=data['phoneNumber'], point=data['point'])
            self.memberRepo.createMember(new_member)
            saved_members = self.memberRepo.searchMembers(data['phoneNumber'])
            if saved_members:
                self.setMember(saved_members[0])
                QMessageBox.information(self.view, "Sukses", f"Member {data['name']} berhasil ditambahkan!")

    def setMember(self, member):
        self.currentMember = member
        self.view.lblMemberName.setText(member.name)
        self.view.lblMemberPoint.setText(f"Points: {member.point}")
        self.view.memberStack.setCurrentIndex(1)

    def handleClearMember(self):
        self.currentMember = None
        self.view.memberStack.setCurrentIndex(0)
        self.view.memberInput.setFocus()

    # ------------------------------------------------------------------
    # LOAD PRODUCTS (UPDATED WITH STOCK)
    # ------------------------------------------------------------------
    def loadProducts(self):
        self.view.productCards.clear() # Bersihkan list lama
        
        # Bersihkan layout
        for i in reversed(range(self.view.scrollLayout.count())): 
            self.view.scrollLayout.itemAt(i).widget().setParent(None)

        row, col = 0, 0
        for product in self.productRepo.getAllProducts():
            # Pass stock info ke View
            currentStock = product.stock if product.stock is not None else 0
            
            card = self.view.createProductCard(product.name, product.price, product.imgPath, product.category, currentStock)
            
            # --- Perbaikan Event Klik Produk ---
            # Simpan referensi productID di card untuk diakses saat klik
            card.productID = product.productID 
            
            if currentStock <= 0:
                card.setStyleSheet(card.styleSheet() + "QFrame { background-color: #f5f5f5; border: 1px dashed #ccc; }")
                # Jika stok habis, hanya tampilkan pesan peringatan
                card.mousePressEvent = lambda e, p=product: QMessageBox.warning(self.view, "Habis", f"Stok {p.name} habis!")
            else:
                # Ganti binding lambda untuk memanggil fungsi terpisah
                # Ini menghindari masalah penutupan (closure issue) dan lebih stabil
                card.mousePressEvent = lambda e, p_id=product.productID: self.handleProductCardClick(p_id)

            self.view.productCards.append(card)
            self.view.scrollLayout.addWidget(card, row, col)
            col += 1
            if col == 4: col = 0; row += 1

    def handleProductCardClick(self, productID):
        # Dapatkan card dari productID
        selected_card = next((card for card in self.view.productCards if getattr(card, 'productID', None) == productID), None)
        if selected_card:
            # Panggil fungsi penambahan order dengan card yang benar
            self.addProductToOrder(selected_card)
        else:
            print(f"Error: Card not found for Product ID {productID}")

    def addProductToOrder(self, card):
        name = card.productName
        product = self.productRepo.getProductByName(name)
        currentStock = product.stock if product.stock is not None else 0

        # Cek apakah item sudah ada di keranjang
        for item in self.orderItems:
            if item["name"] == name:
                # Validasi Stok
                if item["qty"] >= currentStock:
                    QMessageBox.warning(self.view, "Stok Terbatas", f"Stok {name} hanya tersisa {currentStock}!")
                    item["card"]["btnPlus"].setEnabled(False) # Blur/Disable tombol plus
                    return 
                
                # Tambah Qty
                self.changeQty(item, 1)
                return

        # Jika item baru, cek stok minimal 1
        if currentStock < 1:
            QMessageBox.warning(self.view, "Habis", "Stok produk ini habis!")
            return

        # Tambahkan item baru
        if self.activeTransactionPromo == None:
            self.activeTransactionPromo = self.getApplicablePromo(product.productID)
        
        promo = self.activeTransactionPromo
        finalPrice = product.price
        
        if promo and promo.promoType == "DISCOUNT" and promo.targetProductID == product.productID and promo.isValid():
            finalPrice = promo.applyPromo(product.price)

        productPromo = self.getApplicablePromo(product.productID)
        freeQty = 0
        if name == self.getFreeName:
            freeQty = self.getFreeQty
        
        itemData = {
            "name": name,
            "price": finalPrice,
            "qty": 0,
            "paidQty": 0,
            "freeQty": freeQty,
            "promo": productPromo,
            "card": None,
            "maxStock": currentStock # Simpan max stock di item data
        }
        self.view.appendOrderItem(itemData)
        self.orderItems.append(itemData)
        
        itemData["card"]["btnDel"].clicked.connect(lambda: self.deleteOrderItem(itemData))
        itemData["card"]["btnPlus"].clicked.connect(lambda: self.changeQty(itemData, 1))
        itemData["card"]["btnMinus"].clicked.connect(lambda: self.changeQty(itemData, -1))

        self.changeQty(itemData, 1)
        
        # Cek jika stok cuma 1, langsung disable plus
        if currentStock == 1:
             itemData["card"]["btnPlus"].setEnabled(False)

        self.updateTotals()
        
    def changeQty(self, item, delta):
        newQty = item["qty"] + delta
        maxStock = item["maxStock"]

        if newQty < 1: return 
        
        # Validasi Stok saat klik Plus
        if delta > 0:
            if newQty > maxStock:
                QMessageBox.warning(self.view, "Stok Kurang", "Jumlah melebihi stok yang tersedia!")
                item["card"]["btnPlus"].setEnabled(False)
                return
            elif newQty == maxStock:
                # Jika pas di batas, disable button
                item["card"]["btnPlus"].setEnabled(False)
            else:
                item["card"]["btnPlus"].setEnabled(True)
        else:
             # Jika dikurangi, pasti aman untuk di-plus lagi (kecuali maxStock 0/1)
             if newQty < maxStock:
                 item["card"]["btnPlus"].setEnabled(True)

        item["qty"] = newQty
        if delta > 0:
            promo = item["promo"]
            promoItemID = self.productRepo.getProductByName(item["name"]).productID
            if promo and promo.promoType == "buyXGetY" and promoItemID == self.activeTransactionPromo.buyProductID and promo.isValid():
                self.getFreeName = self.productRepo.getProductByID(promo.freeProductID).name
                self.getFreeQty = promo.applyPromo(item["paidQty"])
                if item["name"] != self.getFreeName:
                    for item2 in self.orderItems:
                        if item2["name"] == self.getFreeName:
                            item2["freeQty"] = self.getFreeQty
                            break
                else:
                    item["freeQty"] = self.getFreeQty
        
            if item["qty"] > item["paidQty"] + item["freeQty"]:
                item["paidQty"] += delta

            if promo and promo.promoType == "buyXGetY" and promoItemID == self.activeTransactionPromo.buyProductID and promo.isValid() and item["name"] != self.getFreeName:
                self.getFreeName = self.productRepo.getProductByID(promo.freeProductID).name
                self.getFreeQty = promo.applyPromo(item["paidQty"])
                if item["name"] != self.getFreeName:
                    for item2 in self.orderItems:
                        if item2["name"] == self.getFreeName:
                            item2["freeQty"] = self.getFreeQty
                            item2["paidQty"] = max(item2["qty"] - item2["freeQty"], 0)
                            break


        if delta < 0:
            if item["qty"] < item["paidQty"] + item["freeQty"]:
                item["paidQty"] += delta

            promo = item["promo"]
            promoItemID = self.productRepo.getProductByName(item["name"]).productID
            if promo and promo.promoType == "buyXGetY" and promoItemID == self.activeTransactionPromo.buyProductID and promo.isValid():
                self.getFreeName = self.productRepo.getProductByID(promo.freeProductID).name
                self.getFreeQty = promo.applyPromo(item["paidQty"])
                if item["name"] != self.getFreeName:
                    for item2 in self.orderItems:
                        if item2["name"] == self.getFreeName:
                            item2["freeQty"] = self.getFreeQty
                            break
                else:
                    item["freeQty"] = self.getFreeQty

            if item["qty"] > item["paidQty"] + item["freeQty"]:
                item["paidQty"] -= delta

        item["card"]["qtyLabel"].setText(str(newQty))
        self.updateTotals()

    def deleteOrderItem(self, item):
        self.view.orderLayout.removeWidget(item["card"]["frame"])
        item["card"]["frame"].deleteLater()
        if item in self.orderItems: self.orderItems.remove(item)
        self.updateTransactionPromo()

    def resetOrder(self):
        for item in self.orderItems:
            self.view.resetOrder(item)
        self.orderItems.clear()
        self.activeTransactionPromo = None
        self.total = 0
        self.updateTotals()
        # Refresh product grid agar stok visual reset (opsional, tapi bagus untuk UX)
        self.loadProducts() 

    def updateTotals(self):
        calculatedTotal = 0
        for item in self.orderItems:
            paidQty = item["paidQty"]
            rowTotal = item["price"] * paidQty
            item["card"]["lblTotalItem"].setText(f"Rp {rowTotal:,.0f}")
            calculatedTotal += rowTotal
        self.total = calculatedTotal
        self.view.updateTotals(self.total)
        self.validatePaymentStatus()

    def selectMethod(self, btn):
        self.view.selectMethod(btn)  
        self.validatePaymentStatus()

    def validatePaymentStatus(self):
        # Memanggil logika visual di View untuk mengecek cash vs total
        self.view.changePaymentStatus(self.orderItems)
        
    def selectPayment(self, method):
        self.view.paymentMethod = method

    # ------------------------------------------------------------------
    # CONFIRM PAYMENT (WITH STOCK DEDUCTION)
    # ------------------------------------------------------------------
    def confirmPayment(self):
        if len(self.orderItems) == 0:
            print("Order kosong!")
            return

        products_id_list = []
        
        # 1. Update Stok di Database
        for item in self.orderItems:
            product = self.productRepo.getProductByName(item["name"])
            currentStock = product.stock if product.stock else 0
            qtyBought = item["qty"]
            
            # Kurangi stok
            newStock = currentStock - qtyBought
            if newStock < 0: newStock = 0 # Safety check
            
            self.productRepo.updateStock(product.productID, newStock)

            # Masukkan ke list ID untuk history transaksi
            for i in range(qtyBought):
                products_id_list.append(product.productID)

        # 2. Simpan Transaksi
        transaction = Transaction(
            transactionID=None,
            cashierID=1,
            memberID=self.currentMember.id if self.currentMember else None,
            listProduct=products_id_list,
            promoID=self.activeTransactionPromo.promoID if self.activeTransactionPromo else None,
            paymentMethod=self.view.paymentMethod,
            totalPayment=self.total,
            date=datetime.now()
        )
        
        if self.currentMember:
            newPoints = int(5 * self.total / 100)
            self.currentMember.point += newPoints
            self.memberRepo.updateMember(self.currentMember)

        self.activeTransactionPromo = None
        self.transactionRepo.insertTransaction(transaction)

        latestTransaction = self.transactionRepo.getAll()[-1]
        memberName = "-" if not self.currentMember else self.currentMember.name
        printTransaction(latestTransaction, self.productRepo, memberName, self.orderItems)
        
        QMessageBox.information(self.view, "Sukses", "Transaksi Berhasil & Stok Terupdate!")

        self.resetOrder()
        self.updateTotals()
        self.handleClearMember()
        
        # Reload produk agar tampilan stok di Grid terupdate otomatis
        self.loadProducts()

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
        current_keyword = self.view.searchBox.text().lower()
        self.view.filterProductsAdvanced(category, current_keyword)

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
        if not self.activeTransactionPromo: return
        if self.activeTransactionPromo.targetProductID:
            currentPromoItem = self.productRepo.getProductByID(self.activeTransactionPromo.targetProductID).name
        elif self.activeTransactionPromo.buyProductID:
            currentPromoItem = self.productRepo.getProductByID(self.activeTransactionPromo.buyProductID).name
        else:
            return
        
        for item in self.orderItems:
            if item["name"] == currentPromoItem:
                return
            
        self.activeTransactionPromo = None
        self.getFreeName = None
        self.getFreeQty = 0

        uiUpdateHandle = False
        for item in self.orderItems:
            activePromo = self.getApplicablePromo(self.productRepo.getProductByName(item["name"]).productID)
            if activePromo and activePromo.isValid():
                self.activeTransactionPromo = activePromo
                if activePromo.promoType == "DISCOUNT":
                    item["price"] = activePromo.applyPromo(item["price"])
                elif activePromo.promoType == "buyXGetY":
                    self.getFreeName = self.productRepo.getProductByID(activePromo.freeProductID).name
                    self.getFreeQty = activePromo.applyPromo(item["paidQty"])
                    if item["name"] == self.getFreeName:
                        item["freeQty"] = self.getFreeQty
                    iCount = item["qty"]
                    item["qty"] = 0
                    item["paidQty"] = 0
                    item["freeQty"] = 0
                    for i in range(iCount):
                        uiUpdateHandle = True
                        self.changeQty(item, 1)
                    else:
                        for item2 in self.orderItems:
                            if item2["name"] == self.getFreeName:
                                item2["freeQty"] = self.getFreeQty
                                item2["paidQty"] -= item2["freeQty"]
                                break
                break
        if not uiUpdateHandle:
            self.updateTotals()

    def getDataForReport(self, start: datetime, end: datetime):
        return self.transactionRepo.getByDateRange(start, end)