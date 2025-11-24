# FILE: src/controller/InventoryController.py
from src.model.ProductModel import ProductRepository, Product
from src.view.InventoryView import InventoryView, ProductFormDialog 
from PyQt5.QtWidgets import QMessageBox, QDialog

class InventoryController:
    def __init__(self):
        self.repo = ProductRepository()
        self.view = InventoryView(self)
        self.load_data()
        
    def load_data(self):
        all_products = self.repo.getAllProducts()
        self.view.display_all_products(all_products)
        low_stock = [p for p in all_products if p.stock is not None and p.stock <= 20]
        self.view.display_low_stock_alerts(low_stock)

    def get_product_id_string(self, productID):
        return f"PRD{productID:03d}" if productID is not None else "PRD000"

    def get_product_status(self, product: Product):
        current_stock = product.stock if product.stock is not None else 0
        if current_stock == 0: return "Out"
        elif current_stock <= 10: return "Very Low"
        elif current_stock <= 20: return "Low"
        else: return "In Stock"

    def handle_search(self, text):
        if not text:
            self.load_data()
        else:
            products = self.repo.searchProducts(text)
            self.view.display_all_products(products)

    def handle_restock_click(self, productID):
        product = self.repo.getProductByID(productID)
        if product:
            new_stock = (product.stock or 0) + 10
            self.repo.updateStock(productID, new_stock)
            self.load_data()

    def handle_add_new_stock(self):
        dialog = ProductFormDialog(self.view, product=None)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()
            if not data['name'].strip():
                QMessageBox.warning(self.view, "Warning", "Product Name cannot be empty!")
                return
            new_product = Product(
                name=data['name'], category=data['category'],
                price=data['price'], stock=data['stock'], imgPath="path/to/default.png"
            )
            self.repo.createProduct(new_product)
            self.load_data()
            QMessageBox.information(self.view, "Success", f"Product '{data['name']}' added!")

    def handle_edit_product(self, productID):
        product = self.repo.getProductByID(productID)
        if not product: return
        dialog = ProductFormDialog(self.view, product=product)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()
            self.repo.updateProduct(
                productID, name=data['name'], category=data['category'],
                price=data['price'], stock=data['stock']
            )
            self.load_data()

    def handle_delete_product(self, productID):
        product = self.repo.getProductByID(productID)
        if not product: return
        reply = QMessageBox.question(
            self.view, "Confirm Delete", 
            f"Are you sure you want to delete '{product.name}'?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.repo.deleteProduct(productID)
            self.load_data()

    def get_view(self):
        return self.view