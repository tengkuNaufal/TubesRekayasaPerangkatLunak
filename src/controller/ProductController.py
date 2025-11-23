import sys
from PyQt5.QtWidgets import QMessageBox
from model.ProductModel import Product, ProductRepository 
from view.ProductView import ProductView, ProductFormDialog

class ProductController:
    def __init__(self):
        self.repo = ProductRepository()
        self.view = ProductView()
        self.connectSignals()
        self.refreshData()

    def connectSignals(self):
        """Menghubungkan aksi di View ke fungsi di Controller"""
        try:
            self.view.searchInput.textChanged.disconnect() 
        except TypeError:
            pass 
            
        self.view.searchInput.textChanged.connect(self.handleSearch)
        try:
            self.view.btnAdd.clicked.disconnect()
        except TypeError:
            pass
        self.view.btnAdd.clicked.connect(self.openAddDialog)

        # C. Delete Action logic override
        self.view.deleteProduct = self.handleDelete

        self.view.editProduct = self.handleEdit

    def refreshData(self):
        """Mengambil data dari Model dan mengirim ke View"""
        products = self.repo.getAllProducts()
        self.view.loadData(products)

    def handleSearch(self, text):
        """Logika pencarian"""
        if text:
            results = self.repo.searchProducts(text)
        else:
            results = self.repo.getAllProducts()
        self.view.loadData(results)

    def openAddDialog(self):
        """Membuka dialog tambah produk"""
        categories = self.repo.getAllProductCategories()
        
        dialog = ProductFormDialog(self.view, categories)
        
        if dialog.exec_(): 
            data = dialog.getData()

            if not data['name']:
                QMessageBox.warning(self.view, "Warning", "Product Name cannot be empty!")
                return

            newProduct = Product(
                name=data['name'],
                category=data['category'],
                price=data['price'],
                stock=data['stock'],
                imgPath=data['imgPath']
            )

            self.repo.createProduct(newProduct)
            
            self.refreshData()
            QMessageBox.information(self.view, "Success", "Product added successfully!")

    def handleDelete(self, productId):
        """Menghandle penghapusan data"""
        reply = QMessageBox.question(
            self.view, 'Confirm Delete', 
            'Are you sure you want to delete this product?',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.repo.deleteProduct(productId)
            self.refreshData() 

    def handleEdit(self, product_id):
        """Menangani proses edit produk"""
        product = self.repo.getProductByID(product_id)
        
        if not product:
            return

        categories = self.repo.getAllProductCategories()

        from view.ProductView import ProductFormDialog
        dialog = ProductFormDialog(self.view, categories, product_data=product)

        if dialog.exec_():
            new_data = dialog.getData()
            
            if not new_data['name']:
                QMessageBox.warning(self.view, "Warning", "Product Name cannot be empty!")
                return

            self.repo.updateProduct(
                productID=product_id,
                name=new_data['name'],
                category=new_data['category'],
                price=new_data['price'],
                stock=new_data['stock'],
                imgPath=new_data['imgPath']
            )

            self.refreshData()
            QMessageBox.information(self.view, "Success", "Product updated successfully!")

    def run(self):
        """Menjalankan aplikasi"""
        self.view.show()

