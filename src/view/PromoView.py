import tkinter as tk
from tkinter import ttk, messagebox

class PromoView(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(fill="both", expand=True)
        
        # --- Variables ---
        self.var_id = tk.StringVar()
        self.var_name = tk.StringVar()
        self.var_type = tk.StringVar()
        self.var_start = tk.StringVar(value="2023-01-01")
        self.var_end = tk.StringVar(value="2024-12-31")
        self.var_active = tk.IntVar(value=1)
        
        # Variabel Khusus Diskon
        self.var_disc_type = tk.StringVar(value="PERCENT")
        self.var_disc_val = tk.DoubleVar(value=0)
        self.var_target_pid = tk.IntVar(value=0) # Opsional jika ingin filter produk
        
        # Variabel Khusus Buy X Get Y
        self.var_buy_qty = tk.IntVar(value=0)
        self.var_free_qty = tk.IntVar(value=0)
        # ID produk bisa disederhanakan dulu, atau input manual
        self.var_buy_pid = tk.IntVar(value=0)
        self.var_free_pid = tk.IntVar(value=0)

        self.create_widgets()

    def create_widgets(self):
        # === 1. FORM INPUT ===
        frame_form = ttk.LabelFrame(self, text="Form Promo")
        frame_form.pack(fill="x", padx=10, pady=5)

        # Baris 1: ID (Hidden/Readonly) & Nama
        ttk.Label(frame_form, text="ID Promo:").grid(row=0, column=0, sticky="w", padx=5)
        ttk.Entry(frame_form, textvariable=self.var_id, state="readonly", width=10).grid(row=0, column=1, sticky="w", padx=5)

        ttk.Label(frame_form, text="Nama Promo:").grid(row=0, column=2, sticky="w", padx=5)
        ttk.Entry(frame_form, textvariable=self.var_name, width=25).grid(row=0, column=3, sticky="w", padx=5)

        # Baris 2: Tanggal
        ttk.Label(frame_form, text="Start Date:").grid(row=1, column=0, sticky="w", padx=5)
        ttk.Entry(frame_form, textvariable=self.var_start, width=15).grid(row=1, column=1, sticky="w", padx=5)

        ttk.Label(frame_form, text="End Date:").grid(row=1, column=2, sticky="w", padx=5)
        ttk.Entry(frame_form, textvariable=self.var_end, width=15).grid(row=1, column=3, sticky="w", padx=5)

        # Baris 3: Tipe & Status
        ttk.Label(frame_form, text="Tipe Promo:").grid(row=2, column=0, sticky="w", padx=5)
        self.combo_type = ttk.Combobox(frame_form, textvariable=self.var_type, 
                                       values=["DISCOUNT", "buyXGetY"], state="readonly")
        self.combo_type.grid(row=2, column=1, sticky="w", padx=5)

        ttk.Checkbutton(frame_form, text="Aktif?", variable=self.var_active).grid(row=2, column=3, sticky="w")

        # === 2. INPUT DINAMIS ===
        self.frame_dynamic = ttk.LabelFrame(frame_form, text="Detail Syarat")
        self.frame_dynamic.grid(row=3, column=0, columnspan=4, sticky="ew", padx=5, pady=10)
        
        # Default text
        ttk.Label(self.frame_dynamic, text="Pilih Tipe Promo untuk melihat detail input").pack(pady=5)

        # === 3. TOMBOL AKSI ===
        frame_btn = ttk.Frame(frame_form)
        frame_btn.grid(row=4, column=0, columnspan=4, pady=10)

        self.btn_save = ttk.Button(frame_btn, text="Simpan Baru")
        self.btn_save.pack(side="left", padx=5)
        
        self.btn_update = ttk.Button(frame_btn, text="Update")
        self.btn_update.pack(side="left", padx=5)
        
        self.btn_delete = ttk.Button(frame_btn, text="Hapus")
        self.btn_delete.pack(side="left", padx=5)

        self.btn_clear = ttk.Button(frame_btn, text="Clear Form")
        self.btn_clear.pack(side="left", padx=5)

        # === 4. TABEL DATA ===
        cols = ("ID", "Nama", "Tipe", "Start", "End", "Aktif", "Detail")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=10)
        
        self.tree.heading("ID", text="ID")
        self.tree.column("ID", width=40)
        self.tree.heading("Nama", text="Nama Promo")
        self.tree.column("Nama", width=150)
        self.tree.heading("Tipe", text="Tipe")
        self.tree.column("Tipe", width=80)
        self.tree.heading("Start", text="Start")
        self.tree.column("Start", width=80)
        self.tree.heading("End", text="End")
        self.tree.column("End", width=80)
        self.tree.heading("Aktif", text="Aktif")
        self.tree.column("Aktif", width=50)
        self.tree.heading("Detail", text="Detail Info")
        self.tree.column("Detail", width=250)

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    # --- HELPER METHODS UI ---
    def show_discount_inputs(self):
        self._clear_dynamic()
        ttk.Label(self.frame_dynamic, text="Tipe Potongan:").pack(side="left", padx=5)
        ttk.Combobox(self.frame_dynamic, textvariable=self.var_disc_type, values=["PERCENT", "FIXED"], width=8, state="readonly").pack(side="left")
        
        ttk.Label(self.frame_dynamic, text="Nilai:").pack(side="left", padx=5)
        ttk.Entry(self.frame_dynamic, textvariable=self.var_disc_val, width=10).pack(side="left")

    def show_bogo_inputs(self):
        self._clear_dynamic()
        ttk.Label(self.frame_dynamic, text="Beli (Qty):").pack(side="left", padx=2)
        ttk.Entry(self.frame_dynamic, textvariable=self.var_buy_qty, width=5).pack(side="left")
        
        ttk.Label(self.frame_dynamic, text="Gratis (Qty):").pack(side="left", padx=2)
        ttk.Entry(self.frame_dynamic, textvariable=self.var_free_qty, width=5).pack(side="left")

    def _clear_dynamic(self):
        for widget in self.frame_dynamic.winfo_children():
            widget.destroy()

    def get_data(self):
        """Mengambil data form dalam bentuk Dictionary"""
        return {
            "id": self.var_id.get(),
            "name": self.var_name.get(),
            "type": self.var_type.get(),
            "start": self.var_start.get(),
            "end": self.var_end.get(),
            "active": self.var_active.get(),
            
            # Data Child
            "disc_type": self.var_disc_type.get(),
            "disc_val": self.var_disc_val.get(),
            
            "buy_qty": self.var_buy_qty.get(),
            "free_qty": self.var_free_qty.get()
        }

    def clear_form(self):
        self.var_id.set("")
        self.var_name.set("")
        self.var_type.set("")
        self.var_active.set(1)
        self.var_disc_val.set(0)
        self.var_buy_qty.set(0)
        self.var_free_qty.set(0)
        self._clear_dynamic()
        if self.tree.selection():
            self.tree.selection_remove(self.tree.selection())

    def set_table_data(self, rows):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in rows:
            self.tree.insert("", "end", values=row)