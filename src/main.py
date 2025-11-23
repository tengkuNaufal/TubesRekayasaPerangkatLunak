import tkinter as tk
from tkinter import ttk
from model.MemberModel import Member
from model.PromoModel import Promo

# Import View & Controller
from view.MemberView import MemberView
from view.PromoView import PromoView
from controller.MemberController import MemberController
from controller.PromoController import PromoController

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Casync MVC - Kasir & Promo")
        self.root.geometry("900x600")

        # Init Database saat aplikasi mulai
        Member.InitDB()
        Promo.InitDB()

        # Setup Tab
        notebook = ttk.Notebook(root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # --- TAB MEMBER ---
        # 1. Buat View
        self.member_view = MemberView(notebook)
        # 2. Buat Controller (masukkan View ke dalamnya)
        self.member_controller = MemberController(self.member_view)
        # 3. Masukkan ke Tab
        notebook.add(self.member_view, text="Manajemen Member")

        # --- TAB PROMO ---
        self.promo_view = PromoView(notebook)
        self.promo_controller = PromoController(self.promo_view)
        notebook.add(self.promo_view, text="Manajemen Promo")

if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()