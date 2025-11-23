from tkinter import messagebox
import sqlite3
from model.database import getConnection
from model.MemberModel import Member

class MemberController:
    def __init__(self, view):
        self.view = view
        
        self.view.btn_save.config(command=self.add_member)
        self.view.btn_update.config(command=self.update_member)
        self.view.btn_add_poin.config(command=self.add_poin)
        self.view.btn_redeem_poin.config(command=self.redeem_poin)
        self.view.btn_clear.config(command=self.view.clear_form)
        
        # Hubungkan Tombol Cari
        self.view.btn_cari.config(command=self.search_member)

        self.view.tree.bind("<<TreeviewSelect>>", self.on_select_item)
        self.refresh_table()

    def refresh_table(self):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, phone_number, point FROM members")
        rows = cursor.fetchall()
        conn.close()
        self.view.set_table_data(rows)

    # --- FUNGSI BARU: CARI MEMBER ---
    def search_member(self):
        id_input = self.view.var_id.get()
        
        if not id_input.isdigit():
            messagebox.showwarning("Error", "Masukkan angka ID terlebih dahulu!")
            return

        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM members WHERE id = ?", (id_input,))
        row = cursor.fetchone()
        conn.close()

        if row:
            # Row: (0:id, 1:name, 2:phone, 3:point) -> sesuaikan urutan kolom DB Anda
            # Asumsi urutan DB MemberModel: id, name, point, phone_number
            # Cek MemberModel.InitDB untuk urutan pastinya. 
            # Kalau di InitDB: name, point, phone_number
            # Maka select * biasanya: id, name, point, phone_number
            
            self.view.var_name.set(row[1])
            # Cek posisi kolom, kalau point index 2, phone index 3:
            self.view.var_phone.set(row[3]) 
            messagebox.showinfo("Ditemukan", f"Data Member ID {id_input} dimuat.")
        else:
            messagebox.showerror("Tidak Ditemukan", f"Member dengan ID {id_input} tidak ada.")
            self.view.var_name.set("")
            self.view.var_phone.set("")

    def add_member(self):
        # Logika Add Member tetap sama (ID Otomatis), mengabaikan input ID
        data = self.view.get_form_data()
        
        if not data['name'] or not data['phone']:
            messagebox.showwarning("Validasi", "Nama dan No HP tidak boleh kosong!")
            return

        m = Member(id=None, name=data['name'], point=0, phoneNumber=data['phone'])
        
        if m.add_member():
            messagebox.showinfo("Sukses", f"Member tersimpan. ID Baru: {m.getID()}")
            self.refresh_table()
            self.view.clear_form()
        else:
            messagebox.showerror("Gagal", "Gagal menyimpan member.")

    def update_member(self):
        data = self.view.get_form_data()
        
        # Validasi: ID harus ada angka
        if not data['id_input'] or not data['id_input'].isdigit():
            messagebox.showwarning("Error", "Masukkan ID Member yang valid untuk diupdate!")
            return
            
        mid = int(data['id_input'])
        
        # Cek dulu apakah ID ada di DB
        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()
        cur.execute("SELECT point FROM members WHERE id=?", (mid,))
        res = cur.fetchone()
        conn.close()

        if not res:
            messagebox.showerror("Error", "ID Member tidak ditemukan di database!")
            return
        
        point_lama = res[0]
        
        # Update Data
        m = Member(mid, data['name'], point_lama, data['phone'])
        m.save_state()
        
        messagebox.showinfo("Sukses", f"Info Member ID {mid} berhasil diupdate")
        self.refresh_table()
        self.view.clear_form()

    def on_select_item(self, event):
        sel = self.view.tree.selection()
        if sel:
            vals = self.view.tree.item(sel)['values']
            # Masukkan ke form agar user bisa langsung lihat ID-nya
            self.view.var_id.set(vals[0])
            self.view.var_name.set(vals[1])
            self.view.var_phone.set(vals[2])

    def add_poin(self): self._process_poin(lambda m, p: m.addPoint(p))
    def redeem_poin(self):
        def logic(m, p):
            if not m.redeemPoints(p): raise Exception("Poin kurang!")
        self._process_poin(logic)

    def _process_poin(self, func):
        try:
            # Ambil ID dari input manual, bukan hidden logic
            id_input = self.view.var_id.get()
            if not id_input.isdigit():
                messagebox.showwarning("Error", "Masukkan/Pilih ID Member dulu.")
                return

            mid = int(id_input)
            amount = self.view.get_poin_input()
            
            conn = sqlite3.connect(getConnection())
            cur = conn.cursor()
            cur.execute("SELECT * FROM members WHERE id=?", (mid,))
            row = cur.fetchone()
            conn.close()
            
            if row:
                # Urutan DB: id, name, point, phone
                m = Member(row[0], row[1], row[2], row[3])
                func(m, amount)
                m.save_state()
                self.refresh_table()
                messagebox.showinfo("Sukses", "Saldo Poin Berubah")
            else:
                 messagebox.showerror("Error", "Member tidak ditemukan")
        except Exception as e:
            messagebox.showerror("Gagal", str(e))