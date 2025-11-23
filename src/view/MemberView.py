import tkinter as tk
from tkinter import ttk

class MemberView(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(fill="both", expand=True)
        
        # Variabel Input
        self.var_id = tk.StringVar()
        self.var_name = tk.StringVar()
        self.var_phone = tk.StringVar()
        self.var_poin_input = tk.IntVar(value=0)

        self.create_widgets()

    def create_widgets(self):
        # --- Form Data Member ---
        frame_form = ttk.LabelFrame(self, text="Data Member")
        frame_form.pack(fill="x", padx=10, pady=5)

        # Input ID & Tombol Cari
        ttk.Label(frame_form, text="ID Member:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        frame_id = ttk.Frame(frame_form)
        frame_id.grid(row=0, column=1, sticky="w")
        
        self.ent_id = ttk.Entry(frame_id, textvariable=self.var_id, width=15)
        self.ent_id.pack(side="left")
        self.btn_cari = ttk.Button(frame_id, text="🔍 Cari")
        self.btn_cari.pack(side="left", padx=5)

        # Input Nama
        ttk.Label(frame_form, text="Nama:").grid(row=0, column=2, padx=5, sticky="w")
        ttk.Entry(frame_form, textvariable=self.var_name, width=25).grid(row=0, column=3, sticky="w")

        # Input HP
        ttk.Label(frame_form, text="No HP:").grid(row=0, column=4, padx=5, sticky="w")
        ttk.Entry(frame_form, textvariable=self.var_phone, width=15).grid(row=0, column=5, sticky="w")

        # Tombol Aksi
        frame_btn = ttk.Frame(frame_form)
        frame_btn.grid(row=1, column=0, columnspan=6, pady=10)

        self.btn_save = ttk.Button(frame_btn, text="Simpan Baru")
        self.btn_save.pack(side="left", padx=5)
        
        self.btn_update = ttk.Button(frame_btn, text="Update Info")
        self.btn_update.pack(side="left", padx=5)
        
        self.btn_clear = ttk.Button(frame_btn, text="Reset Form")
        self.btn_clear.pack(side="left", padx=5)

        # --- Transaksi Poin ---
        frame_poin = ttk.LabelFrame(self, text="Transaksi Poin")
        frame_poin.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_poin, text="Jumlah Poin:").pack(side="left", padx=5)
        ttk.Entry(frame_poin, textvariable=self.var_poin_input, width=10).pack(side="left", padx=5)
        
        self.btn_add_poin = ttk.Button(frame_poin, text="Tambah (+)")
        self.btn_add_poin.pack(side="left", padx=5)
        
        self.btn_redeem_poin = ttk.Button(frame_poin, text="Tukar (-)")
        self.btn_redeem_poin.pack(side="left", padx=5)

        # --- Tabel Data ---
        self.tree = ttk.Treeview(self, columns=("ID", "Nama", "HP", "Poin"), show="headings", height=10)
        self.tree.heading("ID", text="ID")
        self.tree.column("ID", width=50, anchor="center")
        self.tree.heading("Nama", text="Nama")
        self.tree.column("Nama", width=200)
        self.tree.heading("HP", text="No HP")
        self.tree.heading("Poin", text="Poin")
        self.tree.column("Poin", width=80, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    # --- Helper untuk Controller ---
    def get_data(self):
        return {
            "id": self.var_id.get(),
            "name": self.var_name.get(),
            "phone": self.var_phone.get()
        }
    
    def get_poin(self):
        try: return self.var_poin_input.get()
        except: return 0

    def clear_form(self):
        self.var_id.set("")
        self.var_name.set("")
        self.var_phone.set("")
        self.var_poin_input.set(0)
        if self.tree.selection():
            self.tree.selection_remove(self.tree.selection())

    def set_table_data(self, rows):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in rows:
            self.tree.insert("", "end", values=row)