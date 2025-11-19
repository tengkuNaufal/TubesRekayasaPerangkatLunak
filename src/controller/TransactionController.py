# controller/TransactionController.py
from datetime import datetime
from model.TransactionModel import Transaction, TransactionRepository

class TransactionController:
    def __init__(self, view):
        self.view = view
        self.repo = TransactionRepository()

        # Connect UI signals
        self.connect_ui()
        self.load_products()
        self.load_existing_orders()

    # ------------------------------------------------------------------
    # CONNECT EVENTS
    # ------------------------------------------------------------------
    def connect_ui(self):
        # Member clear
        self.view.clear_member_btn.clicked.connect(self.clear_member)

        # Payment type
        self.view.cash_btn.clicked.connect(lambda: self.view.select_method(self.view.cash_btn))
        self.view.card_btn.clicked.connect(lambda: self.view.select_method(self.view.card_btn))
        self.view.ewallet_btn.clicked.connect(lambda: self.view.select_method(self.view.ewallet_btn))

        self.view.category_buttons[0].clicked.connect(lambda: self.view.select_category("All"))
        self.view.category_buttons[1].clicked.connect(lambda: self.view.select_category("Beverage"))
        self.view.category_buttons[2].clicked.connect(lambda: self.view.select_category("Food"))
        self.view.category_buttons[3].clicked.connect(lambda: self.view.select_category("Pastry"))
        self.view.category_buttons[4].clicked.connect(lambda: self.view.select_category("Dessert"))


        # Confirm payment
        self.view.confirm_btn.clicked.connect(self.confirm_payment)

        # Each product card click handled dynamically

    # ------------------------------------------------------------------
    # LOAD PRODUCT LIST (dummy for now)
    # ------------------------------------------------------------------
    def load_products(self):
        for card in self.view.product_cards:
            card.mousePressEvent = lambda e, c=card: self.add_product_to_order(c)

    # ------------------------------------------------------------------
    # ADD PRODUCT TO ORDER OVERVIEW
    # ------------------------------------------------------------------
    def add_product_to_order(self, card):
        name = card.product_name
        price = card.product_price

        for item in self.view.order_items:
            if item["name"] == name:
                item["qty"] += 1
                item["qty_label"].setText(str(item["qty"]))
                self.view.update_totals()
                return 

        self.view.append_order_item(name, price)
        self.view.update_totals()
    
    def remove_product_from_order(self, card):
        name = card.product_name

    # Cari item pertama yang namanya sama
        for item in self.view.order_items:
            if item["name"] == name:
                self.view.delete_order_item(item)
                break

        self.view.update_totals()

    # ------------------------------------------------------------------
    # UPDATE TOTALS
    # ------------------------------------------------------------------
    

    # ------------------------------------------------------------------
    # PAYMENT SELECTION
    # ------------------------------------------------------------------
    def select_payment(self, method):
        self.view.payment_method = method

    # ------------------------------------------------------------------
    # CLEAR MEMBER
    # ------------------------------------------------------------------
    def clear_member(self):
        self.view.member_label.setText("Member: -")

    # ------------------------------------------------------------------
    # CONFIRM PAYMENT (SAVE TO DB)
    # ------------------------------------------------------------------
    def confirm_payment(self):
        if len(self.view.order_items) == 0:
            print("Order kosong!")
            return

        products = []
        total_payment = 0

        for item in self.view.order_items:
            products.append(item["name"])
            total_payment += item["price"] * item["qty"]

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

        self.repo.insertTransaction(transaction)
        print("Transaksi berhasil disimpan!")

        self.view.reset_order()
        self.update_totals()

    # ------------------------------------------------------------------
    # LOAD EXISTING ORDERS (OPTIONAL)
    # ------------------------------------------------------------------
    def load_existing_orders(self):
        pass


