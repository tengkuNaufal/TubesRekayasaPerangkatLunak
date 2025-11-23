from ..model.UserModel import UserRepository

class LoginController:
    def __init__(self):
        self.currentUser = None

    def authenticateUser(self, username, password):
        if not username or not password:
            return False, "Username dan Password tidak boleh kosong"

        repo = UserRepository()
        user = repo.getUserByUsername(username)
        
        # Akses atribut camelCase
        if user and user.password == password:
            self.currentUser = user
            return True, "Login Berhasil"
        
        return False, "Username atau Password salah"

    def authorizeRole(self, roleRequired):
        if not self.currentUser:
            return False
        
        if self.currentUser.role == 'Manager':
            return True
        if self.currentUser.role == roleRequired:
            return True
            
        return False
    
    def forgotPassword(self, username, newPassword):
        if not username or not newPassword:
            return False, "Username dan Password Baru harus diisi."

        repo = UserRepository()
        success = repo.updatePasswordByUsername(username, newPassword)
        
        if success:
            return True, "Password berhasil diubah. Silakan login."
        else:
            return False, "Username tidak ditemukan."
            
    def logoutUser(self):
        self.currentUser = None
        return True
    
    def getCurrentUser(self):
        return self.currentUser