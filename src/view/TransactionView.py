from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit,
    QScrollArea, QFrame, QGridLayout, QGraphicsDropShadowEffect, QSizePolicy,
    QSpacerItem, QToolButton, QAbstractScrollArea, QStackedWidget
)
from PyQt5.QtGui import QPixmap, QCursor, QIcon, QColor, QIntValidator
from PyQt5.QtCore import Qt, QSize

class TransactionView(QWidget):
    def __init__(self, logoutCallback=None):
        super().__init__()
        self.logoutCallback = logoutCallback
        self.setWindowTitle("Cashync POS - Cashier Terminal")
        self.setMinimumSize(1280, 800)
        
        # --- Setup Styling Variable ---
        self.colorPrimary = "#104E3A"  # Dark Green
        self.colorAccent = "#FFC107"   # Yellow/Gold
        self.colorBg = "#F8F9FA"       # Light Gray/White
        self.colorDanger = "#d9534f"   # Red
        self.colorDisabled = "#A0A0A0" # Gray for disabled button
        
        self.setStyleSheet(f"background-color: {self.colorBg}; font-family: 'Segoe UI', sans-serif;")

        # --- DATA VARIABLES ---
        self.productCards = []
        self.paymentMethod = "Cash"
        self.categoryButtons = []
        self.currentTotalValue = 0 

        # --- Main Layout ---
        mainLayout = QHBoxLayout(self)
        mainLayout.setContentsMargins(20, 20, 20, 20)
        mainLayout.setSpacing(25)

        # =================================================================
        # BAGIAN KIRI (CATALOG)
        # =================================================================
        leftContainer = QVBoxLayout()
        leftContainer.setSpacing(20)

        # 1. Header
        headerLayout = QHBoxLayout()
        IMAGE_PATH = "src/assets/logo.png"
        logoLabel = QLabel() 
        logo_pixmap = QPixmap(IMAGE_PATH)
        scaled_pixmap = logo_pixmap.scaledToWidth(120, Qt.SmoothTransformation) 
        logoLabel.setPixmap(scaled_pixmap)
        logoLabel.setAlignment(Qt.AlignCenter) 
        
        subtitleLayout = QVBoxLayout()
        titleApp = QLabel("Cashync POS")
        titleApp.setStyleSheet(f"font-size: 16px; font-weight: bold; color: {self.colorPrimary};")
        subtitleApp = QLabel("Cashier Terminal")
        subtitleApp.setStyleSheet("font-size: 12px; color: gray;")
        subtitleLayout.addWidget(titleApp)
        subtitleLayout.addWidget(subtitleApp)
        
        self.logoutBtn = QPushButton("Logout")
        self.logoutBtn.setCursor(QCursor(Qt.PointingHandCursor))
        self.logoutBtn.setStyleSheet("""
            QPushButton { color: #555; border: none; font-weight: bold; text-align: right; }
            QPushButton:hover { color: #d9534f; }
        """)
        self.logoutBtn.clicked.connect(self.handleLogout)

        headerLayout.addWidget(logoLabel)
        headerLayout.addSpacing(10)
        headerLayout.addLayout(subtitleLayout)
        headerLayout.addStretch()
        headerLayout.addWidget(self.logoutBtn)
        leftContainer.addLayout(headerLayout)

        # 2. Search Bar
        self.searchBox = QLineEdit()
        self.searchBox.setPlaceholderText("🔍 Cari produk...")
        self.searchBox.setFixedHeight(45)
        self.searchBox.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd; border-radius: 12px; padding-left: 15px; font-size: 14px; background-color: white;
            }
            QLineEdit:focus { border: 1px solid #104E3A; }
        """)
        leftContainer.addWidget(self.searchBox)

        # 3. Categories
        self.categoryButtonsLayout = QHBoxLayout()
        self.categoryButtonsLayout.setSpacing(10)
        self.categoryButtonsLayout.setAlignment(Qt.AlignLeft)
        leftContainer.addLayout(self.categoryButtonsLayout)

        # 4. Product Grid
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")
        scrollContent = QWidget()
        scrollContent.setStyleSheet("background-color: transparent;")
        
        self.scrollLayout = QGridLayout(scrollContent)
        self.scrollLayout.setSpacing(20)
        self.scrollLayout.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        
        scroll.setWidget(scrollContent)
        leftContainer.addWidget(scroll)

        mainLayout.addLayout(leftContainer, 65)

        # =================================================================
        # BAGIAN KANAN (CART & PAYMENT)
        # =================================================================
        rightContainer = QVBoxLayout()
        rightContainer.setSpacing(15)
        
        # --- Member Info (UPDATED IMPLEMENTATION) ---
        memberBox = QFrame()
        memberBox.setStyleSheet(f"background-color: {self.colorPrimary}; border-radius: 15px;")
        memberBox.setFixedHeight(140)  # Increased height for point usage
        self.addShadow(memberBox)
        
        mbLayout = QVBoxLayout(memberBox)
        mbLayout.setContentsMargins(15, 10, 15, 10)
        mbLayout.setSpacing(8)
        
        lblTitle = QLabel("Member Information")
        lblTitle.setStyleSheet("color: #A0Ceb6; font-size: 11px; font-weight: 600;")
        mbLayout.addWidget(lblTitle)

        self.memberStack = QStackedWidget()
        
        # --- STATE 1: Input Mode ---
        self.pageInput = QWidget()
        inputLayout = QHBoxLayout(self.pageInput)
        inputLayout.setContentsMargins(0, 0, 0, 0)
        inputLayout.setSpacing(8)

        self.memberInput = QLineEdit()
        self.memberInput.setPlaceholderText("No. HP / Nama Member...")
        self.memberInput.setStyleSheet("""
            QLineEdit { 
                border: 1px solid rgba(255,255,255,0.3); border-radius: 8px; 
                padding: 5px 10px; color: white; background-color: rgba(255,255,255,0.1); 
                font-size: 13px;
            }
            QLineEdit::placeholder { color: rgba(255,255,255,0.5); }
            QLineEdit:focus { border: 1px solid #FFC107; background-color: rgba(255,255,255,0.2); }
        """)
        
        self.btnAddMember = QPushButton("+")
        self.btnAddMember.setFixedSize(35, 30)
        self.btnAddMember.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnAddMember.setStyleSheet(f"""
            QPushButton {{ 
                background-color: {self.colorAccent}; color: {self.colorPrimary}; 
                border-radius: 8px; font-weight: bold; font-size: 18px; border: none; 
            }}
            QPushButton:hover {{ background-color: #FFD54F; }}
        """)

        inputLayout.addWidget(self.memberInput)
        inputLayout.addWidget(self.btnAddMember)
        
        # --- STATE 2: Display Mode ---
        self.pageDisplay = QWidget()
        displayLayout = QVBoxLayout(self.pageDisplay)
        displayLayout.setContentsMargins(0, 0, 0, 0)
        displayLayout.setSpacing(5)

        # Top Row: Member Info + Remove Button
        topRowWidget = QWidget()
        topRowLayout = QHBoxLayout(topRowWidget)
        topRowLayout.setContentsMargins(0, 0, 0, 0)
        
        infoVBox = QVBoxLayout()
        infoVBox.setSpacing(0)
        self.lblMemberName = QLabel("-")
        self.lblMemberName.setStyleSheet("color: white; font-size: 16px; font-weight: bold;")
        self.lblMemberPoint = QLabel("Points: 0")
        self.lblMemberPoint.setStyleSheet(f"color: {self.colorAccent}; font-size: 12px; font-weight: 600;")
        infoVBox.addWidget(self.lblMemberName)
        infoVBox.addWidget(self.lblMemberPoint)

        self.btnRemoveMember = QPushButton("✕")
        self.btnRemoveMember.setFixedSize(30, 30)
        self.btnRemoveMember.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnRemoveMember.setStyleSheet("""
            QPushButton { 
                background-color: rgba(255,255,255,0.15); color: white; 
                border-radius: 15px; font-weight: bold; border: none; font-size: 12px;
            }
            QPushButton:hover { background-color: #d9534f; }
        """)

        topRowLayout.addLayout(infoVBox)
        topRowLayout.addStretch()
        topRowLayout.addWidget(self.btnRemoveMember)
        displayLayout.addWidget(topRowWidget)
        
        # --- Point Usage Row ---
        pointUsageWidget = QWidget()
        pointUsageLayout = QHBoxLayout(pointUsageWidget)
        pointUsageLayout.setContentsMargins(0, 5, 0, 0)
        pointUsageLayout.setSpacing(8)
        
        self.pointUsageInput = QLineEdit()
        self.pointUsageInput.setPlaceholderText("Gunakan poin (10 poin = Rp 1.000)")
        self.pointUsageInput.setValidator(QIntValidator(0, 999999))
        self.pointUsageInput.setStyleSheet("""
            QLineEdit { 
                border: 1px solid rgba(255,255,255,0.3); border-radius: 6px; 
                padding: 4px 8px; color: white; background-color: rgba(255,255,255,0.1); 
                font-size: 11px;
            }
            QLineEdit::placeholder { color: rgba(255,255,255,0.5); }
            QLineEdit:focus { border: 1px solid #FFC107; background-color: rgba(255,255,255,0.2); }
        """)
        
        self.btnUseAllPoints = QPushButton("Max")
        self.btnUseAllPoints.setFixedSize(40, 26)
        self.btnUseAllPoints.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnUseAllPoints.setStyleSheet(f"""
            QPushButton {{ 
                background-color: {self.colorAccent}; color: {self.colorPrimary}; 
                border-radius: 6px; font-weight: bold; font-size: 10px; border: none; 
            }}
            QPushButton:hover {{ background-color: #FFD54F; }}
        """)
        
        self.btnApplyPoints = QPushButton("Pakai")
        self.btnApplyPoints.setFixedSize(45, 26)
        self.btnApplyPoints.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnApplyPoints.setStyleSheet(f"""
            QPushButton {{ 
                background-color: #4CAF50; color: white; 
                border-radius: 6px; font-weight: bold; font-size: 10px; border: none; 
            }}
            QPushButton:hover {{ background-color: #45a049; }}
        """)
        
        pointUsageLayout.addWidget(self.pointUsageInput)
        pointUsageLayout.addWidget(self.btnUseAllPoints)
        pointUsageLayout.addWidget(self.btnApplyPoints)
        displayLayout.addWidget(pointUsageWidget)
        
        # --- Point Discount Label ---
        self.lblPointDiscount = QLabel("")
        self.lblPointDiscount.setStyleSheet("color: #90EE90; font-size: 10px; font-weight: 600;")
        self.lblPointDiscount.hide()
        displayLayout.addWidget(self.lblPointDiscount)

        self.memberStack.addWidget(self.pageInput)   
        self.memberStack.addWidget(self.pageDisplay) 

        mbLayout.addWidget(self.memberStack)
        rightContainer.addWidget(memberBox)
        
        # Initialize point usage variables
        self.pointsUsed = 0
        self.pointDiscount = 0

        # --- Order Header ---
        ooHeader = QHBoxLayout()
        self.orderTitle = QLabel("Order Overview")
        self.orderTitle.setStyleSheet(f"font-size: 18px; font-weight: bold; color: {self.colorPrimary};")
        self.clearAllBtn = QPushButton("Clear All")
        self.clearAllBtn.setCursor(QCursor(Qt.PointingHandCursor))
        self.clearAllBtn.setStyleSheet("color: #d9534f; font-weight: bold; border: none;")
        ooHeader.addWidget(self.orderTitle)
        ooHeader.addStretch()
        ooHeader.addWidget(self.clearAllBtn)
        rightContainer.addLayout(ooHeader)

        # --- Order List ---
        orderScroll = QScrollArea()
        orderScroll.setWidgetResizable(True)
        orderScroll.setStyleSheet("border: none; background-color: transparent;")
        orderScroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        self.orderContent = QWidget()
        self.orderContent.setStyleSheet("background-color: transparent;")
        self.orderLayout = QVBoxLayout(self.orderContent)
        self.orderLayout.setSpacing(15)
        self.orderLayout.setAlignment(Qt.AlignTop)
        
        orderScroll.setWidget(self.orderContent)
        rightContainer.addWidget(orderScroll)

        # --- Subtotal ---
        subtotalLayout = QHBoxLayout()
        self.subtotalLabel = QLabel("Rp 0")
        self.subtotalLabel.setStyleSheet(f"font-size: 18px; font-weight: bold; color: {self.colorPrimary};")
        subtotalLayout.addWidget(QLabel("Subtotal", styleSheet="font-size: 14px; color: gray;"))
        subtotalLayout.addStretch()
        subtotalLayout.addWidget(self.subtotalLabel)
        rightContainer.addLayout(subtotalLayout)
        
        # --- Point Discount Display ---
        self.pointDiscountLayout = QHBoxLayout()
        self.lblPointDiscountDisplay = QLabel("Potongan Poin: -Rp 0")
        self.lblPointDiscountDisplay.setStyleSheet("font-size: 13px; color: #4CAF50; font-weight: 600;")
        self.pointDiscountLayout.addWidget(QLabel("Potongan Poin", styleSheet="font-size: 13px; color: #4CAF50;"))
        self.pointDiscountLayout.addStretch()
        self.pointDiscountLayout.addWidget(self.lblPointDiscountDisplay)
        
        # Container widget untuk point discount (untuk bisa hide/show)
        self.pointDiscountContainer = QWidget()
        self.pointDiscountContainer.setLayout(self.pointDiscountLayout)
        self.pointDiscountContainer.hide()
        rightContainer.addWidget(self.pointDiscountContainer)

        # --- Total Box ---
        totalBox = QFrame()
        totalBox.setStyleSheet(f"background-color: {self.colorPrimary}; border-radius: 15px; color: white;")
        totalBox.setFixedHeight(80)
        self.addShadow(totalBox)
        tbLayout = QVBoxLayout(totalBox)
        tbLayout.setContentsMargins(20, 15, 20, 15)
        self.totalAmountLabel = QLabel("Rp 0")
        self.totalAmountLabel.setStyleSheet("color: white; font-size: 22px; font-weight: bold;")
        tbLayout.addWidget(QLabel("Total Pembayaran", styleSheet="color: #A0Ceb6; font-size: 12px;"))
        tbLayout.addWidget(self.totalAmountLabel)
        rightContainer.addWidget(totalBox)

        # --- Payment Methods ---
        rightContainer.addWidget(QLabel("Metode Pembayaran", styleSheet="font-size: 12px; font-weight: bold; color: #555;"))
        
        methodRow = QHBoxLayout()
        methodRow.setSpacing(10)
        
        self.cashBtn = self.createPaymentBtn("Cash", "src/assets/cash_icon.png") 
        self.cardBtn = self.createPaymentBtn("Card", "src/assets/card_icon.png")
        self.ewalletBtn = self.createPaymentBtn("E-Wallet", "src/assets/qr_icon.png")
        
        self.cashBtn.setChecked(True)
        
        methodRow.addWidget(self.cashBtn)
        methodRow.addWidget(self.cardBtn)
        methodRow.addWidget(self.ewalletBtn)
        rightContainer.addLayout(methodRow)
        
        # --- Dynamic Input Area (Stacked Logic) ---
        self.cashContainer = QWidget()
        cashLayout = QVBoxLayout(self.cashContainer)
        cashLayout.setContentsMargins(0, 0, 0, 0)
        
        self.cashInput = QLineEdit()
        self.cashInput.setPlaceholderText("Masukkan nominal (Rp)")
        self.cashInput.setValidator(QIntValidator(0, 999999999))
        self.cashInput.setFixedHeight(45)
        self.cashInput.setStyleSheet("""
            QLineEdit { border: 1px solid #ddd; border-radius: 10px; padding: 10px; font-size: 16px; }
            QLineEdit:focus { border: 1px solid #104E3A; background-color: #F9FDFB; }
        """)
        
        quickMoneyLayout = QHBoxLayout()
        self.btnMoneyPas = self.createQuickMoneyBtn("Uang Pas")
        self.btnMoney50 = self.createQuickMoneyBtn("+50K")
        self.btnMoney100 = self.createQuickMoneyBtn("+100K")
        
        quickMoneyLayout.addWidget(self.btnMoneyPas)
        quickMoneyLayout.addWidget(self.btnMoney50)
        quickMoneyLayout.addWidget(self.btnMoney100)
        
        self.changeLabel = QLabel("Kembalian: Rp 0")
        self.changeLabel.setStyleSheet("font-size: 14px; font-weight: bold; color: #333; margin-top: 5px;")

        cashLayout.addWidget(self.cashInput)
        cashLayout.addLayout(quickMoneyLayout)
        cashLayout.addWidget(self.changeLabel)
        
        self.cardInput = QLineEdit()
        self.cardInput.setPlaceholderText("Masukkan Nomor Kartu / Referensi")
        self.cardInput.setFixedHeight(45)
        self.cardInput.setStyleSheet("""
            QLineEdit { background-color: #F0F0F0; border: none; border-radius: 8px; padding: 10px; }
            QLineEdit:focus { border: 1px solid #104E3A; background-color: #fff; }
        """)
        self.cardInput.hide() 

        rightContainer.addWidget(self.cashContainer)
        rightContainer.addWidget(self.cardInput)

        # --- Confirm Button ---
        self.confirmBtn = QPushButton("Konfirmasi Pembayaran")
        self.confirmBtn.setFixedHeight(50)
        self.confirmBtn.setCursor(QCursor(Qt.PointingHandCursor))
        self.confirmBtn.setEnabled(False)
        self.confirmBtn.setStyleSheet(f"""
            QPushButton {{ background-color: {self.colorDisabled}; color: white; font-size: 14px; font-weight: bold; border-radius: 12px; border: none; }}
        """)
        self.addShadow(self.confirmBtn)
        rightContainer.addWidget(self.confirmBtn)

        mainLayout.addLayout(rightContainer, 35)
        
        # Connect Signals
        self.btnMoneyPas.clicked.connect(self.setMoneyPas)
        self.btnMoney50.clicked.connect(lambda: self.addQuickMoney(50000))
        self.btnMoney100.clicked.connect(lambda: self.addQuickMoney(100000))

    # =================================================================
    # UI HELPER METHODS
    # =================================================================
    def handleLogout(self):
        self.close()
        if self.logoutCallback:
            self.logoutCallback()

    def addShadow(self, widget):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20); shadow.setXOffset(0); shadow.setYOffset(5)
        shadow.setColor(QColor(0, 0, 0, 30))
        widget.setGraphicsEffect(shadow)

    def createCategoryButton(self, label):
        btn = QPushButton(label)
        btn.setCheckable(True)
        btn.setCursor(QCursor(Qt.PointingHandCursor))
        btn.setFixedHeight(35)
        btn.setStyleSheet(f"""
            QPushButton {{ background-color: white; color: #555; border: 1px solid #ddd; border-radius: 17px; padding: 0 20px; font-weight: 600; }}
            QPushButton:checked {{ background-color: {self.colorPrimary}; color: white; border: none; }}
        """)
        return btn

    def createPaymentBtn(self, text, iconPath=""):
        btn = QToolButton()
        btn.setText(text)
        if iconPath: btn.setIcon(QIcon(iconPath))
        else: btn.setIcon(QIcon())
        btn.setIconSize(QSize(32, 32))
        btn.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
        btn.setCheckable(True)
        btn.setCursor(QCursor(Qt.PointingHandCursor))
        btn.setFixedSize(100, 80)
        btn.setStyleSheet(f"""
            QToolButton {{ background-color: white; border: 1px solid #ddd; border-radius: 12px; font-weight: bold; color: #555; padding: 5px; }}
            QToolButton:checked {{ background-color: {self.colorAccent}; color: #333; border: 1px solid {self.colorAccent}; }}
        """)
        return btn

    def createQuickMoneyBtn(self, text):
        btn = QPushButton(text)
        btn.setCursor(QCursor(Qt.PointingHandCursor))
        btn.setFixedHeight(35)
        btn.setStyleSheet("""
            QPushButton { background-color: #e9ecef; border: none; border-radius: 5px; font-weight: bold; color: #495057; }
            QPushButton:hover { background-color: #dee2e6; }
        """)
        return btn

    # UPDATE: Menambahkan parameter STOCK pada fungsi createProductCard
    def createProductCard(self, name, price, imgFile, category, stock=0):
        card = QFrame(); card.setFixedSize(180, 220)
        card.setStyleSheet("""
            QFrame { background-color: white; border-radius: 15px; border: 1px solid #f0f0f0; }
            QFrame:hover { border: 1px solid #104E3A; }
        """)
        self.addShadow(card)
        
        card.productName = name
        card.productPrice = price
        card.productCategory = category

        layout = QVBoxLayout(card); layout.setContentsMargins(10, 10, 10, 10)
        
        # Container Gambar dan Label Stok
        imgContainer = QWidget()
        imgLayout = QHBoxLayout(imgContainer); imgLayout.setContentsMargins(0,0,0,0)
        
        pic = QLabel(); pic.setAlignment(Qt.AlignCenter)
        pix = QPixmap(imgFile)
        if not pix.isNull(): pic.setPixmap(pix.scaled(140, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        else: pic.setText("No Image")
        
        # --- LABEL STOCK (NEW) ---
        stockLabel = QLabel(f"Stok: {stock}")
        stockColor = "#d1fae5" if stock > 0 else "#fee2e2" # Hijau vs Merah
        textColor = "#065f46" if stock > 0 else "#991b1b"
        stockLabel.setStyleSheet(f"background-color: {stockColor}; color: {textColor}; border-radius: 5px; padding: 2px 6px; font-size: 10px; font-weight: bold;")
        
        # Layout untuk menumpuk stok di atas gambar (sederhana menggunakan VBox di dalam Card)
        # Idealnya pakai QStackLayout, tapi disini kita taruh label stok di atas nama saja atau di pojok
        
        layout.addWidget(stockLabel, alignment=Qt.AlignRight) # Stock di pojok kanan atas
        layout.addWidget(pic)
        
        nameLbl = QLabel(name); nameLbl.setWordWrap(True)
        nameLbl.setStyleSheet("font-weight: bold; font-size: 14px; border: none; margin-top: 5px;")
        priceLbl = QLabel(f"Rp {price:,.0f}"); priceLbl.setStyleSheet(f"color: {self.colorPrimary}; font-weight: bold; border: none;")
        
        layout.addWidget(nameLbl); layout.addWidget(priceLbl); layout.addStretch()
        return card

    def appendOrderItem(self, itemData):
        rowFrame = QFrame()
        rowFrame.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #eee;")
        rowFrame.setFixedHeight(100)
        
        layout = QVBoxLayout(rowFrame); layout.setContentsMargins(12, 12, 12, 12); layout.setSpacing(5)
        
        topLayout = QHBoxLayout()
        nameLabel = QLabel(itemData["name"]); nameLabel.setStyleSheet("font-weight: bold; font-size: 13px; border: none;")
        delBtn = QPushButton("🗑"); delBtn.setFixedSize(25, 25); delBtn.setCursor(QCursor(Qt.PointingHandCursor))
        delBtn.setStyleSheet("color: #d9534f; border: none; background: transparent; font-size: 16px;")
        topLayout.addWidget(nameLabel); topLayout.addStretch(); topLayout.addWidget(delBtn)
        
        priceInfo = f"Rp {itemData['price']:,.0f}"
        if itemData["promo"] and itemData["promo"].promoType == "DISCOUNT" and itemData["promo"].isValid(): 
            p = itemData["promo"]
            symbol = "%" if p.discountType == "PERCENT" else ""
            priceInfo += f" (Disc {p.discountValue}{symbol})"
        elif itemData["promo"] and itemData["promo"].promoType == "buyXGetY" and itemData["promo"].isValid(): priceInfo += f" (B{itemData['promo'].buyQty}G{itemData['promo'].freeQty})"
        lblUnitPrice = QLabel(priceInfo); lblUnitPrice.setStyleSheet("color: gray; font-size: 11px; border: none;")

        btmLayout = QHBoxLayout()
        qtyBox = QFrame(); qtyBox.setFixedSize(90, 30); qtyBox.setStyleSheet("background-color: #f8f8f8; border-radius: 5px;")
        qtyLayout = QHBoxLayout(qtyBox); qtyLayout.setContentsMargins(0,0,0,0); qtyLayout.setSpacing(0)
        
        btnMinus = QPushButton("-"); btnMinus.setFixedSize(25, 30); btnMinus.setCursor(QCursor(Qt.PointingHandCursor))
        btnMinus.setStyleSheet("border:none; color: #555; font-weight: bold;")
        qtyLabel = QLabel("1"); qtyLabel.setAlignment(Qt.AlignCenter); qtyLabel.setStyleSheet("border:none; font-weight: bold;")
        
        # Tombol Plus (akan kita referensikan untuk logic disable stock)
        btnPlus = QPushButton("+"); btnPlus.setFixedSize(25, 30); btnPlus.setCursor(QCursor(Qt.PointingHandCursor))
        btnPlus.setStyleSheet(f"QPushButton {{ border:none; background-color: {self.colorPrimary}; color: white; border-radius: 4px; }} QPushButton:disabled {{ background-color: #cccccc; }}")
        
        qtyLayout.addWidget(btnMinus); qtyLayout.addWidget(qtyLabel); qtyLayout.addWidget(btnPlus)
        lblTotalItem = QLabel(f"Rp {itemData['price']:,.0f}"); lblTotalItem.setStyleSheet(f"color: {self.colorPrimary}; font-weight: bold; border: none;")
        btmLayout.addWidget(qtyBox); btmLayout.addStretch(); btmLayout.addWidget(lblTotalItem)

        layout.addLayout(topLayout); layout.addWidget(lblUnitPrice); layout.addLayout(btmLayout)

        itemCard = {
            "frame": rowFrame,
            "qtyLabel": qtyLabel,
            "lblQty": qtyLabel,
            "lblTotalItem": lblTotalItem,
            "btnPlus": btnPlus, # Simpan referensi tombol plus
            "btnMinus": btnMinus,
            "btnDel": delBtn
        }
        itemData["card"] = itemCard

        self.orderLayout.addWidget(rowFrame)
        
    def resetOrder(self, item):
        self.orderLayout.removeWidget(item["card"]["frame"])
        item["card"]["frame"].deleteLater()
        
    def updateQtyItem(self, item):
        item["card"]["qtyLabel"].setText(str(item["qty"]))
        

    def updateTotals(self, subtotal, pointDiscount=0):
        self.currentTotalValue = max(0, subtotal - pointDiscount)
        self.subtotalLabel.setText(f"Rp {subtotal:,.0f}")
        self.totalAmountLabel.setText(f"Rp {self.currentTotalValue:,.0f}")
        
        # Update point discount display
        if pointDiscount > 0:
            self.lblPointDiscountDisplay.setText(f"-Rp {pointDiscount:,.0f}")
            self.pointDiscountContainer.show()
        else:
            self.pointDiscountContainer.hide()
        
    def selectMethod(self, btn):
        self.cashBtn.setChecked(False)
        self.cardBtn.setChecked(False)
        self.ewalletBtn.setChecked(False)
        btn.setChecked(True)
        self.paymentMethod = btn.text()
        
        if btn.text() == "Cash":
            self.cashContainer.show(); self.cardInput.hide(); self.cashInput.setFocus()
        elif btn.text() == "Card":
            self.cashContainer.hide(); self.cardInput.show(); self.cardInput.setFocus()
        else: 
            self.cashContainer.hide(); self.cardInput.hide()

    def addQuickMoney(self, amount):
        currentText = self.cashInput.text()
        if not currentText.isdigit(): currentVal = 0
        else: currentVal = int(currentText)
        self.cashInput.setText(str(currentVal + amount))
        
    def setMoneyPas(self):
        self.cashInput.setText(str(int(self.currentTotalValue)))

    def changePaymentStatus(self, orderItems):
        isValid = False
        if not orderItems:
            self.setConfirmEnabled(False); return

        if self.paymentMethod == "Cash":
            text = self.cashInput.text()
            cashPaid = int(text) if text.isdigit() else 0
            diff = cashPaid - self.currentTotalValue
            if diff >= 0:
                self.changeLabel.setText(f"Kembalian: Rp {diff:,.0f}")
                self.changeLabel.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {self.colorPrimary}; margin-top: 5px;")
                isValid = True
            else:
                self.changeLabel.setText(f"Kurang: Rp {diff:,.0f}")
                self.changeLabel.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {self.colorDanger}; margin-top: 5px;")
                isValid = False
        elif self.paymentMethod == "Card":
            if self.cardInput.text().strip(): isValid = True
        elif self.paymentMethod == "E-Wallet":
            isValid = True
        self.setConfirmEnabled(isValid)

    def setConfirmEnabled(self, enabled):
        self.confirmBtn.setEnabled(enabled)
        if enabled:
            self.confirmBtn.setStyleSheet(f"""
                QPushButton {{ background-color: {self.colorPrimary}; color: white; font-size: 14px; font-weight: bold; border-radius: 12px; border: none; }}
                QPushButton:hover {{ background-color: #0D3E2E; }}
            """)
        else:
            self.confirmBtn.setStyleSheet(f"""
                QPushButton {{ background-color: {self.colorDisabled}; color: white; font-size: 14px; font-weight: bold; border-radius: 12px; border: none; }}
            """)

    def selectCategory(self, category):
        for btn in self.categoryButtons:
            if btn.text() == category: btn.setChecked(True)
            else: btn.setChecked(False)

    def filterProducts(self, category):
        for i in range(self.scrollLayout.count()):
            widget = self.scrollLayout.itemAt(i).widget()
            if widget:
                if category == "All" or widget.productCategory == category: widget.show()
                else: widget.hide() 

    def filterProductsAdvanced(self, category, keyword):
        for i in reversed(range(self.scrollLayout.count())):
            item = self.scrollLayout.itemAt(i)
            if item.widget(): item.widget().setParent(None)
        
        row, col = 0, 0
        for card in self.productCards:
            matchCategory = (category == "All" or card.productCategory == category)
            matchKeyword = (keyword in card.productName.lower())
            if matchCategory and matchKeyword:
                self.scrollLayout.addWidget(card, row, col)
                col += 1
                if col == 4: col = 0; row += 1
                
    def handleLogout(self):
        self.close()
        if self.logoutCallback:
            self.logoutCallback()