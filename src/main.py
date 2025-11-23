import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton
from src.database import initDB
from src.view.FormLogin import FormLogin
from src.view.ManagerDashboard import ManagerDashboard 

class CashierDashboard(QMainWindow):
    def __init__(self, user, logoutCallback):
        super().__init__()
        self.user = user
        self.logoutCallback = logoutCallback 
        self.setWindowTitle(f"Cashync POS - Cashier Mode")
        self.resize(800, 600)
        self.initUI()

    def initUI(self):
        centralWidget = QWidget()
        layout = QVBoxLayout()

        welcomeMsg = QLabel(f"Selamat Datang, {self.user.username}!")
        welcomeMsg.setStyleSheet("font-size: 24px; font-weight: bold; color: #333;")
        layout.addWidget(welcomeMsg)
        
        roleMsg = QLabel("Role: Cashier")
        roleMsg.setStyleSheet("color: #666; margin-bottom: 20px;")
        layout.addWidget(roleMsg)

        btnTransaksi = QPushButton("🛒 Transaksi Baru")
        btnTransaksi.setStyleSheet("padding: 15px; background-color: #0f5132; color: white; font-weight: bold; font-size: 14px;")
        layout.addWidget(btnTransaksi)

        layout.addStretch()
        
        btnLogout = QPushButton("Logout")
        btnLogout.setStyleSheet("background-color: #cc0000; color: white; padding: 8px;")
        btnLogout.clicked.connect(self.handleLogout) 
        layout.addWidget(btnLogout)

        centralWidget.setLayout(layout)
        self.setCentralWidget(centralWidget)

    def handleLogout(self):
        self.close()
        self.logoutCallback()

def main():
    initDB()
    app = QApplication(sys.argv)
    font = app.font()
    font.setFamily("Segoe UI")
    font.setPointSize(10)
    app.setFont(font)

    def showLogin():
        def onLoginSuccess(userModel):
            showDashboard(userModel)
            
        loginView = FormLogin(onLoginSuccess)
        loginView.show()
        app.activeWindow = loginView 

    def showDashboard(userModel):
        def onLogout():
            showLogin()

        if userModel.role == "Manager":
            window = ManagerDashboard(userModel, onLogout)
        else:
            window = CashierDashboard(userModel, onLogout)
            
        window.show()
        app.activeWindow = window

    showLogin()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
