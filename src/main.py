import tkinter as tk
from tkinter import ttk
import os
import sys

# --- SETUP PATH ---
# Memastikan folder 'src' terbaca sebagai module
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

# --- IMPORT MVC COMPONENTS ---
from view.MemberView import MemberView
from controller.MemberController import MemberController

from view.PromoView import PromoView
from controller.PromoController import PromoController

# --- IMPORT REPOSITORY (Untuk Inisialisasi Database) ---
from model.MemberModel import MemberRepository
from model.PromoModel import PromoRepository

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Casync - Sistem Kasir & Promo (MVC)")
        self.root.geometry("1100x700") # Ukuran window agak besar agar lega

        # ========================================================
        # 1. INISIALISASI DATABASE
        # ========================================================
        # Kita panggil Repository sekali saat aplikasi mulai
        # untuk memastikan tabel 'members' dan 'promo' sudah dibuat.
        print("[System] Memeriksa Database...")
        
        # Init Tabel Member
        mem_repo = MemberRepository()
        mem_repo.close()
        
        # Init Tabel Promo
        promo_repo = PromoRepository()
        promo_repo.close()
        
        print("[System] Database siap.")

        # ========================================================
        # 2. SETUP TEMA / STYLE (Opsional)
        # ========================================================
        style = ttk.Style()
        # Pilihan tema: 'clam', 'alt', 'default', 'classic'
        # 'clam' biasanya terlihat lebih modern di Windows/Linux
        style.theme_use('clam') 
        
        # Konfigurasi Font Tab agar lebih terbaca
        style.configure("TNotebook.Tab", font=("Helvetica", 10, "bold"), padding=[10, 5])

        # ========================================================
        # 3. SETUP NAVIGASI TAB
        # ========================================================
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=5, pady=5)

        # --- TAB 1: MANAJEMEN MEMBER ---
        # A. Buat Frame View
        self.member_view = MemberView(self.notebook)
        
        # B. Pasang Controller (Logika) ke View tersebut
        self.member_controller = MemberController(self.member_view)
        
        # C. Masukkan ke Tab
        self.notebook.add(self.member_view, text=" 👤 Manajemen Member ")

        # --- TAB 2: MANAJEMEN PROMO ---
        # A. Buat Frame View
        self.promo_view = PromoView(self.notebook)
        
        # B. Pasang Controller
        self.promo_controller = PromoController(self.promo_view)
        
        # C. Masukkan ke Tab
        self.notebook.add(self.promo_view, text=" 🏷️ Manajemen Promo ")

        # --- TAB 3: INFO (Opsional/Placeholder) ---
        self.tab_info = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_info, text=" ℹ️ Info Aplikasi ")
        
        lbl_info = ttk.Label(self.tab_info, text="Sistem Casync v1.0\nKelompok 06", font=("Arial", 14))
        lbl_info.pack(pady=50)

if __name__ == "__main__":
    # Setup Root Window
    root = tk.Tk()
    
    # Jalankan Aplikasi
    app = MainApp(root)
    
    # Loop Utama GUI
    root.mainloop()