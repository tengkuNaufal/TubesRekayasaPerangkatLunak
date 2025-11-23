import shutil
import os
import time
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
        categories = self.repo.getAllProductCategories()
        dialog = ProductFormDialog(self.view, categories)
        
        if dialog.exec_():
            data = dialog.getData()
            
            # --- LOGIKA MENYIMPAN GAMBAR ---
            final_img_path = ""
            
            # Cek apakah user memilih gambar baru
            if data['selected_image_path']:
                source_path = data['selected_image_path']
                
                # 1. Tentukan Folder Tujuan (img/ di luar src)
                # Asumsi script ini jalan di src/, jadi naik satu level (..) lalu ke img/
                destination_folder = os.path.join(os.getcwd(), "img")
                
                if not os.path.exists(destination_folder):
                    os.makedirs(destination_folder) # Buat folder jika belum ada
                
                # 2. Generate nama file unik (agar tidak bentrok)
                file_ext = os.path.splitext(source_path)[1] # .jpg/.png
                new_filename = f"prod_{int(time.time())}{file_ext}"
                destination_path = os.path.join(destination_folder, new_filename)
                
                # 3. Copy File
                try:
                    shutil.copy(source_path, destination_path)
                    final_img_path = destination_path # Path inilah yang disimpan ke DB
                except Exception as e:
                    print(f"Gagal upload gambar: {e}")
            
            # --- SIMPAN KE DB ---
            new_product = Product(
                name=data['name'],
                category=data['category'],
                price=data['price'],
                stock=data['stock'],
                imgPath=final_img_path # Simpan path tujuan, bukan path asal
            )

            self.repo.createProduct(new_product)
            self.refreshData()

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

