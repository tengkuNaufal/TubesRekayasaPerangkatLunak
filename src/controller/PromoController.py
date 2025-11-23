from tkinter import messagebox
import sqlite3
from model.Database import getConnection
from model.PromoModel import DiscountPromo, BuyXGetYPromo, Promo

class PromoController:
    def __init__(self, view):
        self.view = view
        
        # --- Binding Tombol ---
        self.view.btn_save.config(command=self.add_promo)
        self.view.btn_update.config(command=self.update_promo)
        self.view.btn_cari.config(command=self.search_promo)
        self.view.btn_clear.config(command=self.view.clear_form)
        
        # --- Binding Event ---
        # Saat user pilih tipe di combobox, ubah form input bawahnya
        self.view.combo_type.bind("<<ComboboxSelected>>", self.on_type_changed)
        # Saat tabel diklik, isi form
        self.view.tree.bind("<<TreeviewSelect>>", self.on_select_item)
        
        self.refresh_table()

    def refresh_table(self):
        """Ambil semua promo dan format untuk tabel"""
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM promos")
        rows = cursor.fetchall()
        conn.close()
        
        display_data = []
        for r in rows:
            # Mapping kolom DB (sesuai PromoModel):
            # 0:id, 1:name, 2:type, 3:start, 4:end, 5:active, 
            # 6:disc_type, 7:disc_val, 8:buy_qty, 9:free_qty, 10:free_prod
            
            p_id, name, p_type, start, end = r[0], r[1], r[2], r[3], r[4]
            
            # Buat string detail agar user mudah membaca
            detail = ""
            if p_type == "DISCOUNT":
                detail = f"Diskon {r[7]} ({r[6]})" 
            elif p_type == "BUY_X_GET_Y":
                detail = f"Beli {r[8]} Gratis {r[9]} {r[10]}"
            
            display_data.append((p_id, name, p_type, start, end, detail))
            
        self.view.set_table_data(display_data)

    def on_type_changed(self, event):
        """Ganti inputan sesuai tipe promo"""
        tipe = self.view.var_type.get()
        if tipe == "DISCOUNT":
            self.view.show_discount_inputs()
        elif tipe == "BUY_X_GET_Y":
            self.view.show_bogo_inputs()

    def _create_model_from_form(self):
        """Helper: Membuat objek Model yang sesuai dari input form"""
        data = self.view.get_form_data()
        
        # Validasi ID
        try:
            pid = int(data['id'])
        except ValueError:
            messagebox.showwarning("Error", "ID Promo harus angka!")
            return None

        if data['type'] == "DISCOUNT":
            return DiscountPromo(pid, data['name'], data['start'], data['end'], True, 
                                 data['disc_type'], data['disc_val'])
        elif data['type'] == "BUY_X_GET_Y":
            return BuyXGetYPromo(pid, data['name'], data['start'], data['end'], True,
                                 data['buy_qty'], data['free_qty'], data['free_prod'])
        else:
            messagebox.showwarning("Pilih Tipe", "Silakan pilih Tipe Promo!")
            return None

    def add_promo(self):
        promo = self._create_model_from_form()
        if promo:
            try:
                promo.add_promo()
                messagebox.showinfo("Sukses", "Promo berhasil ditambahkan!")
                self.refresh_table()
                self.view.clear_form()
            except Exception as e:
                messagebox.showerror("Gagal", f"Gagal menyimpan: {e}")

    def update_promo(self):
        # Pastikan ID ada di DB
        data = self.view.get_form_data()
        if not data['id']: 
            return
            
        promo = self._create_model_from_form()
        if promo:
            # Gunakan save_state untuk update
            promo.save_state()
            messagebox.showinfo("Sukses", "Promo berhasil diupdate!")
            self.refresh_table()
            self.view.clear_form()

    def search_promo(self):
        id_input = self.view.var_id.get()
        if not id_input.isdigit():
            messagebox.showwarning("Error", "Masukkan ID angka!")
            return

        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM promos WHERE promo_id = ?", (id_input,))
        row = cursor.fetchone()
        conn.close()

        if row:
            # Isi form dengan data dari DB
            # Row: 0:id, 1:name, 2:type, 3:start, 4:end ...
            self.view.var_name.set(row[1])
            self.view.var_type.set(row[2])
            self.view.var_start.set(row[3])
            self.view.var_end.set(row[4])
            
            # Trigger perubahan UI dinamis
            self.on_type_changed(None)
            
            # Isi data child
            if row[2] == "DISCOUNT":
                self.view.var_disc_type.set(row[6])
                self.view.var_disc_val.set(row[7])
            elif row[2] == "BUY_X_GET_Y":
                self.view.var_buy.set(row[8])
                self.view.var_free.set(row[9])
                self.view.var_prod.set(row[10])
                
            messagebox.showinfo("Ditemukan", f"Promo '{row[1]}' dimuat.")
        else:
            messagebox.showerror("404", "Promo tidak ditemukan")

    def on_select_item(self, event):
        sel = self.view.tree.selection()
        if sel:
            vals = self.view.tree.item(sel)['values']
            # vals = [ID, Nama, Tipe, Start, End, Detail]
            self.view.var_id.set(vals[0])
            # Panggil search agar data lengkap (termasuk data child) terisi
            self.search_promo()