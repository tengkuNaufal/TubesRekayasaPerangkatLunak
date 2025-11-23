from ..model.UserModel import UserRepository

class EmployeeController:
    
    def addEmployee(self, username, password, role):
        if not username or not password:
            return False, "Data tidak lengkap"
        
        repo = UserRepository()
        success = repo.createUser(username, password, role)
        
        if success:
            return True, "Pegawai berhasil ditambahkan"
        else:
            return False, "Gagal menambah pegawai (Username mungkin duplikat)"

    def deleteEmployee(self, userId):
        repo = UserRepository()
        repo.deleteUser(userId)
        return True, "Pegawai berhasil dihapus"

    def getEmployeeList(self):
        repo = UserRepository()
        return repo.getAllUsers()