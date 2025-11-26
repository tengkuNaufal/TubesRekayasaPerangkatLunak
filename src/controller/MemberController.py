import sys
from PyQt5.QtWidgets import QMessageBox, QApplication
from ..model.MemberModel import Member, MemberRepository
from ..view.MemberView import MemberView, MemberFormDialog

class MemberController:
    def __init__(self):
        self.repo = MemberRepository()
        self.view = MemberView()

        self.connectSignals()

        self.refreshData()

    def connectSignals(self):
        """Menghubungkan tombol dan input di View ke fungsi Controller"""
        
        self.view.searchInput.textChanged.connect(self.handleSearch)

        self.view.btnAdd.clicked.connect(self.openAddDialog)

        self.view.findChild(type(self.view.btnAdd), "").clicked.connect(self.handleBack) 

        self.view.editMember = self.handleEdit
        self.view.deleteMember = self.handleDelete
        self.view.btnBack.clicked.connect(self.view.close)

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