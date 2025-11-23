<<<<<<< HEAD
import sys
from PyQt5.QtWidgets import QMessageBox, QApplication
from model.MemberModel import Member, MemberRepository
from view.MemberView import MemberView, MemberFormDialog
=======
from tkinter import messagebox
import sqlite3
from model.Database import getConnection
from model.MemberModel import Member, MemberRepository
>>>>>>> c67fbebfa570cf2bf160a0733109d16adc7969f4

class MemberController:
    def __init__(self):
        self.repo = MemberRepository()
        self.view = MemberView()

        self.connectSignals()

        self.refreshData()

    def connectSignals(self):
        """Menghubungkan tombol dan input di View ke fungsi Controller"""
        
<<<<<<< HEAD
        self.view.searchInput.textChanged.connect(self.handleSearch)

        self.view.btnAdd.clicked.connect(self.openAddDialog)

        self.view.findChild(type(self.view.btnAdd), "").clicked.connect(self.handleBack) 

        self.view.editMember = self.handleEdit
        self.view.deleteMember = self.handleDelete

    def refreshData(self):
        """Mengambil ulang data dari DB dan menampilkannya di tabel"""
        members = self.repo.getAllMembers()
        self.view.loadData(members)

    def handleSearch(self, text):
        """Filter data berdasarkan input pencarian"""
        if text:
            results = self.repo.searchMembers(text)
        else:
            results = self.repo.getAllMembers()
        self.view.loadData(results)

    def openAddDialog(self):
        """Membuka form tambah member"""
        dialog = MemberFormDialog(self.view)
        
        if dialog.exec_(): # Jika user klik Save
            data = dialog.getData()
            
            # Validasi Input
            if not data['name'] or not data['phoneNumber']:
                QMessageBox.warning(self.view, "Validasi Gagal", "Nama dan Nomor HP tidak boleh kosong!")
                return

            # Buat Objek Member Baru
            new_member = Member(
                name=data['name'],
                phoneNumber=data['phoneNumber'],
                point=data['point']
            )

            # Simpan ke Database
            self.repo.createMember(new_member)
            
            # Refresh Tabel
            self.refreshData()
            QMessageBox.information(self.view, "Sukses", "Member berhasil ditambahkan!")

    def handleEdit(self, member_id):
        """Membuka form edit member"""
        # 1. Ambil data member lama dari DB
        member = self.repo.getMemberByID(member_id)
        
        if not member:
            QMessageBox.critical(self.view, "Error", "Data member tidak ditemukan!")
            return

        # 2. Buka Dialog dengan data yang sudah terisi
        dialog = MemberFormDialog(self.view, member_data=member)

        if dialog.exec_():
            data = dialog.getData()
            
            # Update objek member
            member.name = data['name']
            member.phoneNumber = data['phoneNumber']
            member.point = data['point']

            # Update ke Database
            self.repo.updateMember(member)
            
            # Refresh Tabel
            self.refreshData()
            QMessageBox.information(self.view, "Sukses", "Data member berhasil diperbarui!")

    def handleDelete(self, member_id):
        """Menghapus member"""
        reply = QMessageBox.question(
            self.view, 'Konfirmasi Hapus', 
            'Apakah Anda yakin ingin menghapus member ini? Data point akan hilang permanen.',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.repo.deleteMember(member_id)
            self.refreshData()

    def handleBack(self):
        print("Kembali ke Dashboard...")

    def run(self):
        """Menampilkan UI"""
        self.view.show()

=======
        # Binding Tombol
        self.view.btn_save.config(command=self.add_member)
        self.view.btn_update.config(command=self.update_member)
        self.view.btn_cari.config(command=self.search_member)
        self.view.btn_clear.config(command=self.view.clear_form)
        self.view.btn_add_poin.config(command=self.add_poin)
        self.view.btn_redeem_poin.config(command=self.redeem_poin)
        
        self.view.tree.bind("<<TreeviewSelect>>", self.on_select_item)
        
        # Init DB (Panggil dummy repo untuk create table jika belum ada)
        repo = MemberRepository()
        repo.close()
        
        self.refresh_table()

    def refresh_table(self):
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id, name, phone_number, point FROM members")
            rows = cursor.fetchall()
            self.view.set_table_data(rows)
        except Exception as e:
            print("Error table:", e)
        finally:
            conn.close()

    def _prepare_repo(self, m_obj):
        """
        Menyalin data dari Member (Data) ke MemberRepository (Logika)
        agar repository bisa bekerja.
        """
        repo = MemberRepository()
        
        # PERBAIKAN DI SINI: Akses atribut langsung, bukan pakai getID()
        # Kita set versi biasa (.name) dan versi underscore (._name) 
        # untuk jaga-jaga karena model Anda tidak konsisten.
        
        repo.id = m_obj.id
        repo._id = m_obj.id  # Jaga-jaga
        
        repo.name = m_obj.name
        repo._name = m_obj.name
        
        repo.phoneNumber = m_obj.phoneNumber
        repo._phoneNumber = m_obj.phoneNumber
        
        repo.point = m_obj.point
        repo._point = m_obj.point
        
        return repo

    def add_member(self):
        data = self.view.get_data()
        if not data['name'] or not data['phone']:
            messagebox.showwarning("Validasi", "Nama dan No HP harus diisi!")
            return

        # Buat Data Object (Member)
        m = Member(id=None, name=data['name'], point=0, phoneNumber=data['phone'])
        
        # Masukkan ke Repository
        repo = self._prepare_repo(m)
        
        if repo.add_member():
            # Kita tidak bisa menampilkan ID baru karena MemberRepository.add_member() 
            # milik Anda tidak me-return ID baru (hanya return True).
            messagebox.showinfo("Sukses", "Member berhasil ditambahkan!")
            self.refresh_table()
            self.view.clear_form()
        else:
            messagebox.showerror("Gagal", "Gagal menyimpan data.")
        
        repo.close()

    def update_member(self):
        data = self.view.get_data()
        if not data['id'] or not data['id'].isdigit():
            messagebox.showwarning("Error", "Pilih Member dulu!")
            return
            
        mid = int(data['id'])
        
        # Ambil Poin Lama
        current_point = 0
        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()
        cur.execute("SELECT point FROM members WHERE id=?", (mid,))
        row = cur.fetchone()
        conn.close()
        if row: current_point = row[0]
        
        # Update
        m = Member(mid, data['name'], current_point, data['phone'])
        repo = self._prepare_repo(m)
        
        repo.saveState() 
        self.refresh_table()
        self.view.clear_form()
        messagebox.showinfo("Sukses", "Data diupdate")
        repo.close()

    def search_member(self):
        id_input = self.view.var_id.get()
        if not id_input.isdigit(): return

        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()
        cur.execute("SELECT * FROM members WHERE id=?", (id_input,))
        row = cur.fetchone()
        conn.close()
        
        if row:
            self.view.var_name.set(row[1])
            self.view.var_phone.set(row[3]) # Index 3 = phone_number
            messagebox.showinfo("Ketemu", f"Member: {row[1]}\nPoin: {row[2]}")
        else:
            messagebox.showerror("404", "ID tidak ditemukan")

    # --- TRANSAKSI POIN (LOGIKA DIUBAH TOTAL) ---
    # Karena logic addPoint/redeemPoints ada di REPOSITORY, bukan di MEMBER.
    
    def add_poin(self): 
        # Kita kirim fungsi lambda yang menerima (repo, amount)
        self._process_poin(lambda repo, p: repo.addPoint(p))

    def redeem_poin(self): 
        def logic(repo, p):
            if not repo.redeemPoints(p): 
                raise Exception("Poin Kurang!")
        self._process_poin(logic)

    def _process_poin(self, logic_func):
        try:
            id_input = self.view.var_id.get()
            if not id_input.isdigit(): 
                messagebox.showwarning("Error", "Pilih ID dulu")
                return
            
            mid = int(id_input)
            amt = self.view.get_poin()
            
            # 1. Ambil Data dari DB
            conn = sqlite3.connect(getConnection())
            cur = conn.cursor()
            cur.execute("SELECT * FROM members WHERE id=?", (mid,))
            row = cur.fetchone()
            conn.close()
            
            if row:
                # 2. Buat Data Object Member (Row: id, name, point, phone)
                m = Member(row[0], row[1], row[2], row[3])
                
                # 3. Siapkan Repository
                repo = self._prepare_repo(m)
                
                # 4. Jalankan Logika PADA REPOSITORY (bukan pada m)
                logic_func(repo, amt)
                
                # 5. Simpan
                repo.saveState()
                repo.close()
                
                self.refresh_table()
                messagebox.showinfo("Sukses", "Saldo Poin Berubah")
            else:
                messagebox.showerror("Error", "Member tidak ditemukan")
        except Exception as e:
            messagebox.showerror("Gagal", str(e))

    def on_select_item(self, event):
        sel = self.view.tree.selection()
        if sel:
            vals = self.view.tree.item(sel)['values']
            self.view.var_id.set(vals[0])
            self.view.var_name.set(vals[1])
            self.view.var_phone.set(vals[2])
>>>>>>> c67fbebfa570cf2bf160a0733109d16adc7969f4
