from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtCore import QDate
from src.model.PromoModel import PromoRepository, DiscountPromo, BuyXGetYPromo
# IMPORT TAMBAHAN:
from src.model.ProductModel import ProductRepository 
from src.view.PromoView import PromoForm

class PromoController:
    def __init__(self, view):
        self.view = view
        self.repo = PromoRepository()
        self.prod_repo = ProductRepository() # Inisialisasi Repo Produk

        # Signal Connection
        self.view.btn_add.clicked.connect(self.open_add_form)
        self.view.btn_refresh.clicked.connect(self.load_data)
        self.view.btn_delete.clicked.connect(self.delete_promo)
        self.view.btn_edit.clicked.connect(self.open_edit_form)

        self.load_data()

    def load_data(self):
        promos = self.repo.getAllPromos()
        table_rows = []
        for p in promos:
            status = "Aktif" if p.isActive else "Non-Aktif"
            periode = f"{p.startDate}\ns/d {p.endDate}"
            
            detail = "-"
            if p.promoType == "DISCOUNT":
                sym = "%" if p.discountType == "PERCENT" else " IDR"
                detail = f"Diskon {p.discountValue}{sym}"
            elif p.promoType == "buyXGetY":
                detail = f"Beli {p.buyQty} Gratis {p.freeQty}"

            table_rows.append([p.promoID, p.name, p.promoType, periode, status, detail])
            
        self.view.set_table_data(table_rows)

    def open_add_form(self):
        form = PromoForm()
        
        # LOAD DATA PRODUK DARI DATABASE DAN KIRIM KE FORM
        products = self.prod_repo.getAllProducts()
        form.set_product_choices(products)
        
        if form.exec_():
            self.save_promo(form.get_data())

    def save_promo(self, data):
        try:
            if not data['name']: return
            
            promo = None
            if data['type'] == "DISCOUNT":
                promo = DiscountPromo(
                    name=data['name'], startDate=data['start'], endDate=data['end'],
                    isActive=data['active'], discountType=data['disc_type'],
                    discountValue=data['disc_val'], targetProductID=data['target_pid']
                )
            elif data['type'] == "buyXGetY":
                promo = BuyXGetYPromo(
                    name=data['name'], startDate=data['start'], endDate=data['end'],
                    isActive=data['active'], buyQty=data['buy_qty'], freeQty=data['free_qty'],
                    buyProductID=data['buy_pid'], freeProductID=data['free_pid']
                )
            
            if promo:
                self.repo.createPromo(promo)
                self.load_data()
                QMessageBox.information(None, "Sukses", "Promo berhasil disimpan.")
                
        except Exception as e:
            QMessageBox.critical(None, "Error", str(e))

    def open_edit_form(self):
        pid = self.view.get_selected_id()
        if not pid:
            QMessageBox.warning(None, "Pilih Data", "Pilih promo yang ingin diedit.")
            return
            
        p = self.repo.getPromoByID(pid)
        if not p: return

        form = PromoForm(title="Edit Promo")
        
        # LOAD DATA PRODUK JUGA SAAT EDIT
        products = self.prod_repo.getAllProducts()
        form.set_product_choices(products)

        # Populate Data
        form.inp_id.setText(str(p.promoID))
        form.inp_name.setText(p.name)
        form.inp_type.setCurrentText(p.promoType)
        form.inp_type.setEnabled(False) 
        
        qstart = QDate.fromString(p.startDate, "yyyy-MM-dd")
        qend = QDate.fromString(p.endDate, "yyyy-MM-dd")
        form.inp_start.setDate(qstart)
        form.inp_end.setDate(qend)
        form.chk_active.setChecked(bool(p.isActive))
        
        form.on_type_change(p.promoType)
        
        # Populate Detail & Set Dropdown (PAKAI helper set_combo_selection)
        if p.promoType == "DISCOUNT":
            form.inp_disc_type.setCurrentText(p.discountType)
            form.inp_disc_val.setText(str(p.discountValue))
            form.set_combo_selection(form.inp_target_pid, p.targetProductID)

        elif p.promoType == "buyXGetY":
            form.inp_buy_qty.setText(str(p.buyQty))
            form.inp_free_qty.setText(str(p.freeQty))
            form.set_combo_selection(form.inp_buy_pid, p.buyProductID)
            form.set_combo_selection(form.inp_free_pid, p.freeProductID)

        if form.exec_():
            self.update_promo(pid, form.get_data())

    def update_promo(self, pid, data):
        update_data = {
            "name": data['name'], "startDate": data['start'], 
            "endDate": data['end'], "isActive": data['active']
        }
        if data['type'] == "DISCOUNT":
            update_data.update({"discountType": data['disc_type'], 
                                "discountValue": data['disc_val'], "targetProductID": data['target_pid']})
        elif data['type'] == "buyXGetY":
            update_data.update({"buyQty": data['buy_qty'], "freeQty": data['free_qty'],
                                "buyProductID": data['buy_pid'], "freeProductID": data['free_pid']})
        
        self.repo.updatePromo(pid, **update_data)
        self.load_data()
        QMessageBox.information(None, "Sukses", "Update berhasil.")

    def delete_promo(self):
        pid = self.view.get_selected_id()
        if not pid: return
        
        ans = QMessageBox.question(None, "Konfirmasi", "Yakin hapus promo ini?", 
                                   QMessageBox.Yes | QMessageBox.No)
        if ans == QMessageBox.Yes:
            self.repo.deletePromo(pid)
            self.load_data()