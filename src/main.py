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
        """Handle logic for showing different dashboards based on role"""
        def onLogout():
            showLogin()

        window = None  # Initialize the window to avoid UnboundLocalError

        if userModel.role == "Manager":
            # Show Manager Dashboard
            window = ManagerDashboard(userModel, onLogout)
        elif userModel.role == "Cashier":
            # Show Transaction View for Cashiers (Cashier's main view for handling transactions)
            view = TransactionView()
            controller = TransactionController(view)
            view.show()
            app.activeWindow = view
            return  # Early return so we don't try to show the 'window' after returning
        else:
            # Handle unexpected roles here (optional, can default to Cashier or show error)
            print("Unknown role, defaulting to Cashier view.")
            view = TransactionView()  # Fallback to the Cashier view if role is unknown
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
