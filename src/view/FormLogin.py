from PyQt5.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QFrame, QGraphicsDropShadowEffect,
                             QSizePolicy, QDialog, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QFont, QCursor
from ..controller.LoginController import LoginController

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

        self.label_user = QLabel("Username:")
        self.label_user.setStyleSheet("font-weight: bold; color: #555;")
        
        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Masukkan username lama...")
        self.input_user.setStyleSheet(self.inputStyle())
   
        self.label_pass = QLabel("Password Baru:")
        self.label_pass.setStyleSheet("font-weight: bold; color: #555;")
        
        self.input_new_pass = QLineEdit()
        self.input_new_pass.setPlaceholderText("Masukkan password baru...")
        self.input_new_pass.setEchoMode(QLineEdit.Password) 
        self.input_new_pass.setStyleSheet(self.inputStyle())
        
        self.btn_submit = QPushButton("Simpan Password Baru")
        self.btn_submit.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_submit.setStyleSheet("""
            QPushButton { background-color: #0f5132; color: white; padding: 10px; border-radius: 5px; font-weight: bold;}
            QPushButton:hover { background-color: #0a3622; }
        """)
        self.btn_submit.clicked.connect(self.submitForgotPassword)
        
        layout.addWidget(self.label_user)
        layout.addWidget(self.input_user)
        layout.addWidget(self.label_pass)
        layout.addWidget(self.input_new_pass)
        layout.addSpacing(10)
        layout.addWidget(self.btn_submit)
        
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
        username = self.input_user.text().strip()
        new_password = self.input_new_pass.text().strip()
        
        success, message = self.controller.forgotPassword(username, new_password)
        
        if success:
            QMessageBox.information(self, "Sukses", message)
            self.accept() 
        else:
            QMessageBox.warning(self, "Gagal", message)

class FormLogin(QWidget):
    def __init__(self, main_app_callback):
        super().__init__()
        self.controller = LoginController()
        self.main_app_callback = main_app_callback
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Cashync POS - Login")
        self.resize(1000, 600)
        self.setStyleSheet("background-color: #fcf8f5;") 

        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        left_container = QFrame()
        left_container.setStyleSheet("background-color: #f5f0e6;") 
        left_layout = QVBoxLayout(left_container)
        left_layout.setAlignment(Qt.AlignCenter)

        illustration_label = QLabel("🛒") 
        illustration_label.setAlignment(Qt.AlignCenter)
        illustration_label.setStyleSheet("font-size: 100px;")
        
        title_label = QLabel("Sistem Kasir Retail")
        title_label.setStyleSheet("font-size: 28px; font-weight: bold; color: #0f5132; margin-top: 20px;")
        title_label.setAlignment(Qt.AlignCenter)

        subtitle_label = QLabel("Kelola transaksi dengan mudah dan efisien")
        subtitle_label.setStyleSheet("font-size: 14px; color: #555;")
        subtitle_label.setAlignment(Qt.AlignCenter)

        left_layout.addStretch()
        left_layout.addWidget(illustration_label)
        left_layout.addWidget(title_label)
        left_layout.addWidget(subtitle_label)
        left_layout.addStretch()

        right_container = QFrame()
        right_container.setStyleSheet("background-color: #eef5f0;") 
        right_layout = QVBoxLayout(right_container)
        right_layout.setAlignment(Qt.AlignCenter)

        login_card = QFrame()
        login_card.setFixedWidth(400)
        login_card.setStyleSheet("""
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
        login_card.setGraphicsEffect(shadow)

        card_layout = QVBoxLayout(login_card)
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(15)

        logo_label = QLabel("ca⚡ync") 
        logo_label.setAlignment(Qt.AlignCenter)
        logo_label.setStyleSheet("font-size: 24px; font-weight: 900; color: #0f5132; margin-bottom: 10px;")

        header_label = QLabel("Point of Sale System")
        header_label.setAlignment(Qt.AlignCenter)
        header_label.setStyleSheet("font-size: 14px; color: #666; margin-bottom: 20px;")

        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Masukkan username")
        self.input_user.setStyleSheet(self.inputStyle())

        self.input_pass = QLineEdit()
        self.input_pass.setPlaceholderText("Masukkan password")
        self.input_pass.setEchoMode(QLineEdit.Password)
        self.input_pass.setStyleSheet(self.inputStyle())

        self.error_box = QFrame()
        self.error_box.setStyleSheet("background-color: #ffe6e6; border: 1px solid #ffcccc; border-radius: 5px;")
        self.error_box.setVisible(False)
        err_layout = QHBoxLayout(self.error_box)
        err_layout.setContentsMargins(10, 5, 10, 5)
        self.error_label = QLabel("Username atau password salah")
        self.error_label.setStyleSheet("color: #cc0000; font-size: 12px; border: none; background: transparent;")
        err_layout.addWidget(self.error_label)

        btn_layout = QHBoxLayout()
        
        self.btn_login = QPushButton("Login")
        self.btn_login.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_login.setStyleSheet("""
            QPushButton { background-color: #0f5132; color: white; font-weight: bold; padding: 10px; border-radius: 5px; border: none;}
            QPushButton:hover { background-color: #0a3622; }
        """)
        self.btn_login.clicked.connect(self.submitLogin)

        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_reset.setStyleSheet("""
            QPushButton { background-color: #f0f0f0; color: #333; font-weight: bold; padding: 10px; border-radius: 5px; border: 1px solid #ddd;}
            QPushButton:hover { background-color: #e0e0e0; }
        """)
        self.btn_reset.clicked.connect(self.resetForm)

        btn_layout.addWidget(self.btn_login)
        btn_layout.addWidget(self.btn_reset)

        self.btn_forgot = QPushButton("Lupa Password?")
        self.btn_forgot.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_forgot.setStyleSheet("background: transparent; color: #0f5132; border: none; font-size: 12px;")
        self.btn_forgot.clicked.connect(self.showForgotPasswordForm)

        card_layout.addWidget(logo_label)
        card_layout.addWidget(header_label)
        
        lbl_u = QLabel("Username")
        lbl_u.setStyleSheet("font-weight: bold; font-size: 12px; color: #333;")
        card_layout.addWidget(lbl_u)
        card_layout.addWidget(self.input_user)
        
        lbl_p = QLabel("Password")
        lbl_p.setStyleSheet("font-weight: bold; font-size: 12px; color: #333;")
        card_layout.addWidget(lbl_p)
        card_layout.addWidget(self.input_pass)
        
        card_layout.addWidget(self.error_box) 
        card_layout.addLayout(btn_layout)
        card_layout.addWidget(self.btn_forgot, alignment=Qt.AlignCenter)

        right_layout.addStretch()
        right_layout.addWidget(login_card)
        right_layout.addStretch()
        right_layout.addSpacing(20)

        footer = QLabel("© 2025 Cashync POS System. With love from Rokudenashi.")
        footer.setStyleSheet("color: #888; font-size: 10px;")
        footer.setAlignment(Qt.AlignCenter)
        right_layout.addWidget(footer)


        main_layout.addWidget(left_container, 45) 
        main_layout.addWidget(right_container, 55) 
        self.setLayout(main_layout)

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
        username = self.input_user.text().strip()
        password = self.input_pass.text().strip()
        
        success, message = self.controller.authenticateUser(username, password)
        
        if success:
            self.error_box.setVisible(False)
            current_user = self.controller.getCurrentUser()
            self.main_app_callback(current_user)
            self.close()
        else:
            self.error_label.setText(message)
            self.error_box.setVisible(True)
            self.input_pass.clear()

    def resetForm(self):
        self.input_user.clear()
        self.input_pass.clear()
        self.error_box.setVisible(False)

    def showForgotPasswordForm(self):
        dialog = ForgotPasswordDialog(self.controller)
        dialog.exec_()