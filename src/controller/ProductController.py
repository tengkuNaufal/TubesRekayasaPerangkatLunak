import shutil
import os
import time
from PyQt5.QtWidgets import QMessageBox
from ..model.ProductModel import Product, ProductRepository 
from ..view.ProductView import ProductView, ProductFormDialog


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

        self.view.btnBack.clicked.connect(self.view.close)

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
        
        # Loop agar dialog tidak tertutup jika validasi gagal
        while dialog.exec_():
            data = dialog.getData()
            
            # 1. VALIDASI NAMA KOSONG
            if not data['name'].strip():
                QMessageBox.warning(self.view, "Warning", "Product Name cannot be empty!")
                continue # Kembali ke dialog

            # 2. VALIDASI NAMA KEMBAR (DUPLICATE)
            if self._isNameDuplicate(data['name']):
                QMessageBox.warning(self.view, "Duplicate", f"Product name '{data['name']}' already exists!\nPlease choose a different name.")
                continue # Kembali ke dialog, jangan di-save dulu

            # Jika lolos validasi, proses simpan
            final_img_path = self.processImageUpload(data['selected_image_path'])
            
            new_product = Product(
                name=data['name'],
                category=data['category'],
                price=data['price'],
                stock=data['stock'],
                imgPath=final_img_path
            )

            self.repo.createProduct(new_product)
            self.refreshData()
            break # Keluar dari loop while

    def processImageUpload(self, source_path):
        """Handle copy gambar ke folder img"""
        if not source_path: return ""
        
        destination_folder = os.path.join(os.getcwd(), "img")
        if not os.path.exists(destination_folder):
            os.makedirs(destination_folder)
            
        file_ext = os.path.splitext(source_path)[1]
        new_filename = f"prod_{int(time.time())}{file_ext}"
        destination_path = os.path.join(destination_folder, new_filename)
        
        try:
            shutil.copy(source_path, destination_path)
            return destination_path
        except Exception as e:
            print(f"Gagal upload gambar: {e}")
            return ""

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
        if not product: return

        categories = self.repo.getAllProductCategories()
        dialog = ProductFormDialog(self.view, categories, product_data=product)

        # Loop validasi
        while dialog.exec_():
            new_data = dialog.getData()
            
            # 1. VALIDASI NAMA KOSONG
            if not new_data['name'].strip():
                QMessageBox.warning(self.view, "Warning", "Product Name cannot be empty!")
                continue

            # 2. VALIDASI DUPLIKASI (Exclude ID sendiri)
            # Kita kirim product_id agar sistem tahu "Nama ini milik saya sendiri, jadi boleh dipakai"
            if self._isNameDuplicate(new_data['name'], exclude_id=product_id):
                 QMessageBox.warning(self.view, "Duplicate", f"Product name '{new_data['name']}' is already taken by another product.")
                 continue

            # LOGIKA GAMBAR UPDATE
            if new_data['selected_image_path']:
                final_img_path = self.processImageUpload(new_data['selected_image_path'])
            else:
                final_img_path = product.imgPath # Pakai gambar lama

            self.repo.updateProduct(
                productID=product_id,
                name=new_data['name'],
                category=new_data['category'],
                price=new_data['price'],
                stock=new_data['stock'],
                imgPath=final_img_path
            )

            self.refreshData()
            QMessageBox.information(self.view, "Success", "Product updated successfully!")
            break

    def _isNameDuplicate(self, new_name, exclude_id=None):
        """
        Mengecek apakah nama sudah ada.
        :param new_name: Nama yang akan dicek
        :param exclude_id: ID produk sendiri (digunakan saat Edit agar tidak bentrok dengan diri sendiri)
        """
        all_products = self.repo.getAllProducts()
        for prod in all_products:
            # Cek case-insensitive (Coffee == coffee)
            if prod.name.lower() == new_name.lower():
                # Jika exclude_id ada (Mode Edit), dan ID nya sama, maka abaikan (bukan duplikat)
                if exclude_id is not None and prod.productID == exclude_id:
                    continue
                return True # Ditemukan nama yang sama di produk lain
        return False

    def run(self):
        """Menjalankan aplikasi"""
        self.view.show()

