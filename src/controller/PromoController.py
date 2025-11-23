from tkinter import messagebox
from model.PromoModel import PromoRepository, DiscountPromo, BuyXGetYPromo

class PromoController:
    def __init__(self, view):
        self.view = view
        self.repo = PromoRepository() # Inisialisasi Repository
        
        # Binding UI
        self.view.btn_save.config(command=self.save_promo)
        self.view.btn_update.config(command=self.update_promo)
        self.view.btn_delete.config(command=self.delete_promo)
        self.view.btn_clear.config(command=self.view.clear_form)
        
        self.view.combo_type.bind("<<ComboboxSelected>>", self.on_type_changed)
        self.view.tree.bind("<<TreeviewSelect>>", self.on_select_item)
        
        self.load_data()

    def load_data(self):
        # Ambil list object Promo dari Repo
        promos = self.repo.getAllPromos()
        
        display_list = []
        for p in promos:
            # Format tampilan tabel
            detail = ""
            if p.promoType == "DISCOUNT":
                detail = f"{p.discountValue} ({p.discountType})"
            elif p.promoType == "buyXGetY":
                detail = f"Beli {p.buyQty} Gratis {p.freeQty}"
            
            status = "Aktif" if p.isActive else "Mati"
            
            display_list.append((
                p.promoID, p.name, p.promoType, 
                p.startDate, p.endDate, status, detail
            ))
            
        self.view.set_table_data(display_list)

    def on_type_changed(self, event):
        tipe = self.view.var_type.get()
        if tipe == "DISCOUNT":
            self.view.show_discount_inputs()
        elif tipe == "buyXGetY":
            self.view.show_bogo_inputs()

    def save_promo(self):
        data = self.view.get_data()
        
        if not data['name']:
            messagebox.showwarning("Validasi", "Nama Promo harus diisi")
            return

        # Factory Logic: Buat Objek berdasarkan tipe
        promo_obj = None
        if data['type'] == "DISCOUNT":
            promo_obj = DiscountPromo(
                name=data['name'], 
                startDate=data['start'], 
                endDate=data['end'],
                isActive=data['active'],
                discountType=data['disc_type'],
                discountValue=data['disc_val']
            )
        elif data['type'] == "buyXGetY":
            promo_obj = BuyXGetYPromo(
                name=data['name'], 
                startDate=data['start'], 
                endDate=data['end'],
                isActive=data['active'],
                buyQty=data['buy_qty'],
                freeQty=data['free_qty']
            )
        else:
            messagebox.showwarning("Validasi", "Pilih Tipe Promo")
            return

        # Simpan ke DB via Repository
        try:
            self.repo.createPromo(promo_obj)
            messagebox.showinfo("Sukses", "Promo berhasil ditambahkan")
            self.load_data()
            self.view.clear_form()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update_promo(self):
        data = self.view.get_data()
        if not data['id']:
            messagebox.showwarning("Error", "Pilih promo dari tabel dulu!")
            return

        promo_id = int(data['id'])
        
        # Siapkan data dictionary untuk **kwargs di repository
        data_update = {
            "name": data['name'],
            "startDate": data['start'],
            "endDate": data['end'],
            "isActive": data['active']
        }
        
        # Tambahkan field spesifik sesuai tipe
        if data['type'] == "DISCOUNT":
            data_update["discountType"] = data['disc_type']
            data_update["discountValue"] = data['disc_val']
        elif data['type'] == "buyXGetY":
            data_update["buyQty"] = data['buy_qty']
            data_update["freeQty"] = data['free_qty']

        try:
            # Panggil fungsi updatePromo(promoID, **kwargs)
            self.repo.updatePromo(promo_id, **data_update)
            
            messagebox.showinfo("Sukses", "Promo berhasil diupdate")
            self.load_data()
            self.view.clear_form()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete_promo(self):
        promo_id = self.view.var_id.get()
        if not promo_id: return
        
        if messagebox.askyesno("Hapus", "Yakin hapus promo ini?"):
            self.repo.deletePromo(int(promo_id))
            self.load_data()
            self.view.clear_form()

    def on_select_item(self, event):
        sel = self.view.tree.selection()
        if sel:
            # Ambil ID dari kolom pertama treeview
            item_vals = self.view.tree.item(sel)['values']
            promo_id = item_vals[0]
            
            # Ambil data lengkap dari Repository (karena treeview tidak menampilkan semua field)
            p = self.repo.getPromoByID(promo_id)
            
            if p:
                self.view.var_id.set(p.promoID)
                self.view.var_name.set(p.name)
                self.view.var_start.set(p.startDate)
                self.view.var_end.set(p.endDate)
                self.view.var_active.set(p.isActive)
                self.view.var_type.set(p.promoType)
                
                # Trigger perubahan UI
                self.on_type_changed(None)
                
                # Isi field spesifik
                if p.promoType == "DISCOUNT":
                    self.view.var_disc_type.set(p.discountType)
                    self.view.var_disc_val.set(p.discountValue)
                elif p.promoType == "buyXGetY":
                    self.view.var_buy_qty.set(p.buyQty)
                    self.view.var_free_qty.set(p.freeQty)