import tkinter as tk
from tkinter import ttk

class MemberView(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(fill="both", expand=True)
        
        self.var_id = tk.StringVar() # Hapus default "Otomatis"
        self.var_name = tk.StringVar()
        self.var_phone = tk.StringVar()
        self.var_poin_input = tk.IntVar(value=0)

        self.create_widgets()

    def create_widgets(self):
        frame_form = ttk.LabelFrame(self, text="Data Member")
        frame_form.pack(fill="x", padx=10, pady=5)

        # --- UBAH DI SINI: Tambahkan Tombol Cari & Entry Normal ---
        ttk.Label(frame_form, text="ID Member:").grid(row=0, column=0, padx=5, pady=5)
        
        # Frame kecil untuk menyatukan Entry ID dan Tombol Cari
        frame_id = ttk.Frame(frame_form)
        frame_id.grid(row=0, column=1, sticky="w")
        
        self.ent_id = ttk.Entry(frame_id, textvariable=self.var_id, width=10) # State normal
        self.ent_id.pack(side="left")
        
        self.btn_cari = ttk.Button(frame_id, text="Cari ID")
        self.btn_cari.pack(side="left", padx=5)

        ttk.Label(frame_form, text="Nama:").grid(row=0, column=2, padx=5)
        ttk.Entry(frame_form, textvariable=self.var_name).grid(row=0, column=3)

        ttk.Label(frame_form, text="No HP:").grid(row=0, column=4, padx=5)
        ttk.Entry(frame_form, textvariable=self.var_phone).grid(row=0, column=5)

        # Tombol Aksi
        self.btn_save = ttk.Button(frame_form, text="Simpan Baru (Auto ID)")
        self.btn_save.grid(row=1, column=0, columnspan=2, pady=10, padx=5)
        
        self.btn_update = ttk.Button(frame_form, text="Update Info")
        self.btn_update.grid(row=1, column=2, columnspan=2, pady=10, padx=5)
        
        self.btn_clear = ttk.Button(frame_form, text="Reset Form")
        self.btn_clear.grid(row=1, column=4, columnspan=2, pady=10, padx=5)

        # --- Transaksi Poin (SAMA) ---
        frame_poin = ttk.LabelFrame(self, text="Transaksi Poin")
        frame_poin.pack(fill="x", padx=10, pady=5)
        ttk.Label(frame_poin, text="Jumlah Poin:").pack(side="left", padx=5)
        ttk.Entry(frame_poin, textvariable=self.var_poin_input, width=10).pack(side="left", padx=5)
        self.btn_add_poin = ttk.Button(frame_poin, text="Tambah (+)")
        self.btn_add_poin.pack(side="left", padx=5)
        self.btn_redeem_poin = ttk.Button(frame_poin, text="Tukar (-)")
        self.btn_redeem_poin.pack(side="left", padx=5)

        # --- Tabel (SAMA) ---
        self.tree = ttk.Treeview(self, columns=("ID", "Nama", "HP", "Poin"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nama", text="Nama")
        self.tree.heading("HP", text="No HP")
        self.tree.heading("Poin", text="Poin")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def get_form_data(self):
        return {
            "id_input": self.var_id.get(), # Ambil apa yang diketik user
            "name": self.var_name.get(),
            "phone": self.var_phone.get()
        }

    def get_poin_input(self): return self.var_poin_input.get()

    def clear_form(self):
        self.var_id.set("")
        self.var_name.set("")
        self.var_phone.set("")
        self.var_poin_input.set(0)

    def set_table_data(self, rows):
        for item in self.tree.get_children(): self.tree.delete(item)
        for row in rows: self.tree.insert("", "end", values=row)