from PyQt5.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QFrame, QGraphicsDropShadowEffect,
                             QDialog, QMessageBox)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QColor, QCursor, QPixmap
from src.controller.LoginController import LoginController

class ForgotPasswordDialog(QDialog):
    def __init__(self, controller):
        super().__init__()
        self.setWindowTitle("Ganti Password") 
        self.controller = controller
        self.setStyleSheet("background-color: white;")
        self.initUI()

    def initUI(self):
        self.setFixedWidth(400)
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(40, 40, 40, 40)

        title = QLabel("Ubah Password")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #333;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.labelUser = QLabel("Username:")
        self.labelUser.setStyleSheet("font-weight: bold; color: #555;")
        
        self.inputUser = QLineEdit()
        self.inputUser.setPlaceholderText("Masukkan username lama...")
        self.inputUser.setStyleSheet(self.inputStyle())
    
        self.labelPass = QLabel("Password Baru:")
        self.labelPass.setStyleSheet("font-weight: bold; color: #555;")
        
        self.inputNewPass = QLineEdit()
        self.inputNewPass.setPlaceholderText("Masukkan password baru...")
        self.inputNewPass.setEchoMode(QLineEdit.Password) 
        self.inputNewPass.setStyleSheet(self.inputStyle())
        
        self.btnSubmit = QPushButton("Simpan Password Baru")
        self.btnSubmit.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnSubmit.setStyleSheet("""
            QPushButton { background-color: #0f5132; color: white; padding: 10px; border-radius: 5px; font-weight: bold;}
            QPushButton:hover { background-color: #0a3622; }
        """)
        self.btnSubmit.clicked.connect(self.submitForgotPassword)
        
        layout.addWidget(self.labelUser)
        layout.addWidget(self.inputUser)
        layout.addWidget(self.labelPass)
        layout.addWidget(self.inputNewPass)
        layout.addSpacing(10)
        layout.addWidget(self.btnSubmit)
        
        self.setLayout(layout)

    def inputStyle(self):
        return """
            QLineEdit {
                border: 1px solid #ccc;
                border-radius: 5px;
                padding: 8px;
                background-color: #fafafa;
            }
            QLineEdit:focus {
                border: 1px solid #0f5132;
                background-color: #fff;
            }
        """

    def submitForgotPassword(self):
        username = self.inputUser.text().strip()
        newPassword = self.inputNewPass.text().strip()
        
        success, message = self.controller.forgotPassword(username, newPassword)
        
        if success:
            QMessageBox.information(self, "Sukses", message)
            self.accept() 
        else:
            QMessageBox.warning(self, "Gagal", message)

class FormLogin(QWidget):
    def __init__(self, mainAppCallback):
        super().__init__()
        self.controller = LoginController()
        self.mainAppCallback = mainAppCallback
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Cashync POS - Login")
        self.resize(1000, 600)
        self.setStyleSheet("background-color: #fcf8f5;") 

        mainLayout = QHBoxLayout()
        mainLayout.setContentsMargins(0, 0, 0, 0)
        mainLayout.setSpacing(0)

        leftContainer = QFrame()
        leftContainer.setStyleSheet("background-color: #f5f0e6;") 
        leftLayout = QVBoxLayout(leftContainer)
        leftLayout.setAlignment(Qt.AlignCenter)

        CASHIER_ILLUSTRATION_PATH = "src/assets/cashier.png"
        illustrationLabel = QLabel()
        illustrationLabel.setAlignment(Qt.AlignCenter)
        cashier_pixmap = QPixmap(CASHIER_ILLUSTRATION_PATH)
        scaled_illustration = cashier_pixmap.scaled(QSize(300, 300), 
                                                    Qt.KeepAspectRatio, 
                                                    Qt.SmoothTransformation)
        illustrationLabel.setPixmap(scaled_illustration)
        
        titleLabel = QLabel("Sistem Kasir Retail")
        titleLabel.setStyleSheet("font-size: 28px; font-weight: bold; color: #0f5132; margin-top: 20px;")
        titleLabel.setAlignment(Qt.AlignCenter)

        subtitleLabel = QLabel("Kelola transaksi dengan mudah dan efisien")
        subtitleLabel.setStyleSheet("font-size: 14px; color: #555;")
        subtitleLabel.setAlignment(Qt.AlignCenter)

        leftLayout.addStretch()
        leftLayout.addWidget(illustrationLabel)
        leftLayout.addWidget(titleLabel)
        leftLayout.addWidget(subtitleLabel)
        leftLayout.addStretch()

        rightContainer = QFrame()
        rightContainer.setStyleSheet("background-color: #eef5f0;") 
        rightLayout = QVBoxLayout(rightContainer)
        rightLayout.setAlignment(Qt.AlignCenter)

        loginCard = QFrame()
        loginCard.setFixedWidth(400)
        loginCard.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
            }
        """)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(5)
        shadow.setColor(QColor(0, 0, 0, 30))
        loginCard.setGraphicsEffect(shadow)

        cardLayout = QVBoxLayout(loginCard)
        cardLayout.setContentsMargins(40, 40, 40, 40)
        cardLayout.setSpacing(15)

        IMAGE_PATH = "src/assets/logo.png"
        logoLabel = QLabel() 
        logo_pixmap = QPixmap(IMAGE_PATH)
        scaled_pixmap = logo_pixmap.scaledToWidth(120, Qt.SmoothTransformation) 
        logoLabel.setPixmap(scaled_pixmap)
        logoLabel.setAlignment(Qt.AlignCenter) 

        self.inputUser = QLineEdit()
        self.inputUser.setPlaceholderText("Masukkan username")
        self.inputUser.setStyleSheet(self.inputStyle())

        self.inputPass = QLineEdit()
        self.inputPass.setPlaceholderText("Masukkan password")
        self.inputPass.setEchoMode(QLineEdit.Password)
        self.inputPass.setStyleSheet(self.inputStyle())

        self.errorBox = QFrame()
        self.errorBox.setStyleSheet("background-color: #ffe6e6; border: 1px solid #ffcccc; border-radius: 5px;")
        self.errorBox.setVisible(False)
        errLayout = QHBoxLayout(self.errorBox)
        errLayout.setContentsMargins(10, 5, 10, 5)
        self.errorLabel = QLabel("Username atau password salah")
        self.errorLabel.setStyleSheet("color: #cc0000; font-size: 12px; border: none; background: transparent;")
        errLayout.addWidget(self.errorLabel)

        btnLayout = QHBoxLayout()
        
        self.btnLogin = QPushButton("Login")
        self.btnLogin.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnLogin.setStyleSheet("""
            QPushButton { background-color: #0f5132; color: white; font-weight: bold; padding: 10px; border-radius: 5px; border: none;}
            QPushButton:hover { background-color: #0a3622; }
        """)
        self.btnLogin.clicked.connect(self.submitLogin)

        self.btnReset = QPushButton("Reset")
        self.btnReset.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnReset.setStyleSheet("""
            QPushButton { background-color: #f0f0f0; color: #333; font-weight: bold; padding: 10px; border-radius: 5px; border: 1px solid #ddd;}
            QPushButton:hover { background-color: #e0e0e0; }
        """)
        self.btnReset.clicked.connect(self.resetForm)

        btnLayout.addWidget(self.btnLogin)
        btnLayout.addWidget(self.btnReset)

        self.btnForgot = QPushButton("Lupa Password?")
        self.btnForgot.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnForgot.setStyleSheet("background: transparent; color: #0f5132; border: none; font-size: 12px;")
        self.btnForgot.clicked.connect(self.showForgotPasswordForm)

        cardLayout.addWidget(logoLabel)
        
        lblUser = QLabel("Username")
        lblUser.setStyleSheet("font-weight: bold; font-size: 12px; color: #333;")
        cardLayout.addWidget(lblUser)
        cardLayout.addWidget(self.inputUser)
        
        lblPass = QLabel("Password")
        lblPass.setStyleSheet("font-weight: bold; font-size: 12px; color: #333;")
        cardLayout.addWidget(lblPass)
        cardLayout.addWidget(self.inputPass)
        
        cardLayout.addWidget(self.errorBox) 
        cardLayout.addLayout(btnLayout)
        cardLayout.addWidget(self.btnForgot, alignment=Qt.AlignCenter)

        rightLayout.addStretch()
        rightLayout.addWidget(loginCard)
        rightLayout.addStretch()
        rightLayout.addSpacing(20)

        footer = QLabel("© 2025 Cashync POS System. With love from Rokudenashi.")
        footer.setStyleSheet("color: #888; font-size: 10px;")
        footer.setAlignment(Qt.AlignCenter)
        rightLayout.addWidget(footer)

        mainLayout.addWidget(leftContainer, 45) 
        mainLayout.addWidget(rightContainer, 55) 
        self.setLayout(mainLayout)

    def inputStyle(self):
        return """
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 8px;
                background-color: #fafafa;
                color: #333;
            }
            QLineEdit:focus {
                border: 1px solid #0f5132;
                background-color: #fff;
            }
        """

    def submitLogin(self):
        username = self.inputUser.text().strip()
        password = self.inputPass.text().strip()
        
        success, message = self.controller.authenticateUser(username, password)
        
        if success:
            self.errorBox.setVisible(False)
            currentUser = self.controller.getCurrentUser()
            self.mainAppCallback(currentUser)
            self.close()
        else:
            self.errorLabel.setText(message)
            self.errorBox.setVisible(True)
            self.inputPass.clear()

    def resetForm(self):
        self.inputUser.clear()
        self.inputPass.clear()
        self.errorBox.setVisible(False)

    def showForgotPasswordForm(self):
        dialog = ForgotPasswordDialog(self.controller)
        dialog.exec_()