from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton
import sys
from src.model.database import initDB
from src.controller.TransactionController import TransactionController
from src.view.TransactionView import TransactionView
from src.view.FormLogin import FormLogin
from src.view.ManagerDashboard import ManagerDashboard

def main():
    initDB()  # Initialize the database
    app = QApplication(sys.argv)
    
    # Set default font for the app
    font = app.font()
    font.setFamily("Segoe UI")
    font.setPointSize(10)
    app.setFont(font)

    def showLogin():
        # Show the login form
        def onLoginSuccess(userModel):
            showDashboard(userModel)
            
        loginView = FormLogin(onLoginSuccess)
        loginView.show()
        app.activeWindow = loginView 

    def showDashboard(userModel):
        def onLogout():
            showLogin()

        window = None

        if userModel.role == "Manager":
            window = ManagerDashboard(userModel, onLogout)
        elif userModel.role == "Cashier":
            view = TransactionView(onLogout)  # PASS CALLBACK HERE
            controller = TransactionController(view)
            view.show()
            app.activeWindow = view
            return
        else:
            view = TransactionView(onLogout)  # PASS CALLBACK HERE TOO
            controller = TransactionController(view)
            view.show()
            app.activeWindow = view
            return

        if window:
            window.show()
            app.activeWindow = window

    showLogin()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
