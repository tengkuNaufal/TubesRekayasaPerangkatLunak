import tkinter as tk
from tkinter import ttk

class PromoView(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(fill="both", expand=True)
        
        # --- VARIABEL UI ---
        self.var_id = tk.StringVar()
        self.var_name = tk.StringVar()
        self.var_start = tk.StringVar(value="2023-01-01")
        self.var_end = tk.StringVar(value="2024-12-31")
        self.var_type = tk.StringVar()
        
        # Variabel Khusus Diskon
        self.var_disc_type = tk.StringVar(value="PERCENT")
        self.var_disc_val = tk.DoubleVar(value=0)
        
        # Variabel Khusus BOGO (Buy X Get Y)
        self.var_buy = tk.IntVar(value=0)
        self.var_free = tk.IntVar(value=0)
        self.var_prod = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):
        # === BAGIAN 1: FORM INPUT ===
        frame_form = ttk.LabelFrame(self, text="Data Promo")
        frame_form.pack(fill="x", padx=10, pady=5)

        # Baris 1: ID (dengan tombol Cari) & Nama
        ttk.Label(frame_form, text="ID Promo:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
        frame_id = ttk.Frame(frame_form)
        frame_id.grid(row=0, column=1, sticky="w")
        self.ent_id = ttk.Entry(frame_id, textvariable=self.var_id, width=10)
        self.ent_id.pack(side="left")
        self.btn_cari = ttk.Button(frame_id, text="🔍")
        self.btn_cari.pack(side="left", padx=2)

        ttk.Label(frame_form, text="Nama Promo:").grid(row=0, column=2, padx=5, sticky="w")
        ttk.Entry(frame_form, textvariable=self.var_name, width=25).grid(row=0, column=3, sticky="w")

        # Baris 2: Tanggal
        ttk.Label(frame_form, text="Start (YYYY-MM-DD):").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        ttk.Entry(frame_form, textvariable=self.var_start).grid(row=1, column=1, sticky="w")
        
        ttk.Label(frame_form, text="End (YYYY-MM-DD):").grid(row=1, column=2, padx=5, sticky="w")
        ttk.Entry(frame_form, textvariable=self.var_end).grid(row=1, column=3, sticky="w")

        # Baris 3: Tipe Promo
        ttk.Label(frame_form, text="Tipe Promo:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.combo_type = ttk.Combobox(frame_form, textvariable=self.var_type, 
                                       values=["DISCOUNT", "BUY_X_GET_Y"], state="readonly")
        self.combo_type.grid(row=2, column=1, sticky="w")
        # (Event binding ada di Controller)

        # === BAGIAN 2: INPUT DINAMIS (Berubah sesuai Tipe) ===
        self.frame_dynamic = ttk.LabelFrame(frame_form, text="Detail Syarat Promo")
        self.frame_dynamic.grid(row=3, column=0, columnspan=4, sticky="ew", padx=5, pady=5)
        
        # Default kosong
        ttk.Label(self.frame_dynamic, text="Pilih Tipe Promo terlebih dahulu...").pack(pady=10)

        # === TOMBOL AKSI ===
        frame_btn = ttk.Frame(frame_form)
        frame_btn.grid(row=4, column=0, columnspan=4, pady=10)

        self.btn_save = ttk.Button(frame_btn, text="Simpan Baru")
        self.btn_save.pack(side="left", padx=5)
        
        self.btn_update = ttk.Button(frame_btn, text="Update Promo")
        self.btn_update.pack(side="left", padx=5)
        
        self.btn_clear = ttk.Button(frame_btn, text="Reset Form")
        self.btn_clear.pack(side="left", padx=5)

        # === BAGIAN 3: TABEL DATA ===
        self.tree = ttk.Treeview(self, columns=("ID", "Nama", "Tipe", "Start", "End", "Detail"), show="headings", height=8)
        
        self.tree.heading("ID", text="ID")
        self.tree.column("ID", width=50, anchor="center")
        self.tree.heading("Nama", text="Nama Promo")
        self.tree.heading("Tipe", text="Tipe")
        self.tree.column("Tipe", width=100)
        self.tree.heading("Start", text="Mulai")
        self.tree.column("Start", width=80)
        self.tree.heading("End", text="Selesai")
        self.tree.column("End", width=80)
        self.tree.heading("Detail", text="Detail Bonus/Diskon")
        self.tree.column("Detail", width=250)

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    # --- HELPER METHODS UI ---
    
    def show_discount_inputs(self):
        """Menampilkan inputan khusus Diskon"""
        self._clear_dynamic_frame()
        
        ttk.Label(self.frame_dynamic, text="Jenis Potongan:").pack(side="left", padx=5)
        ttk.Combobox(self.frame_dynamic, textvariable=self.var_disc_type, 
                     values=["PERCENT", "FIXED"], width=10, state="readonly").pack(side="left")
        
        ttk.Label(self.frame_dynamic, text="Nilai:").pack(side="left", padx=5)
        ttk.Entry(self.frame_dynamic, textvariable=self.var_disc_val, width=10).pack(side="left")

    def show_bogo_inputs(self):
        """Menampilkan inputan khusus Buy X Get Y"""
        self._clear_dynamic_frame()
        
        ttk.Label(self.frame_dynamic, text="Beli Qty:").pack(side="left", padx=2)
        ttk.Entry(self.frame_dynamic, textvariable=self.var_buy, width=5).pack(side="left", padx=2)
        
        ttk.Label(self.frame_dynamic, text="Gratis Qty:").pack(side="left", padx=2)
        ttk.Entry(self.frame_dynamic, textvariable=self.var_free, width=5).pack(side="left", padx=2)
        
        ttk.Label(self.frame_dynamic, text="Produk:").pack(side="left", padx=2)
        ttk.Entry(self.frame_dynamic, textvariable=self.var_prod, width=15).pack(side="left", padx=2)

    def _clear_dynamic_frame(self):
        for widget in self.frame_dynamic.winfo_children():
            widget.destroy()

    def get_form_data(self):
        return {
            "id": self.var_id.get(),
            "name": self.var_name.get(),
            "start": self.var_start.get(),
            "end": self.var_end.get(),
            "type": self.var_type.get(),
            # Data child
            "disc_type": self.var_disc_type.get(),
            "disc_val": self.var_disc_val.get(),
            "buy_qty": self.var_buy.get(),
            "free_qty": self.var_free.get(),
            "free_prod": self.var_prod.get()
        }

    def clear_form(self):
        self.var_id.set("")
        self.var_name.set("")
        self.var_type.set("")
        self._clear_dynamic_frame() # Hapus inputan dinamis
        # Reset variabel child ke default
        self.var_disc_val.set(0)
        self.var_buy.set(0)
        self.var_free.set(0)
        self.var_prod.set("")

    def set_table_data(self, rows):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in rows:
            self.tree.insert("", "end", values=row)