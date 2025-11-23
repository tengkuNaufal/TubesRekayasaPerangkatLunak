from PyQt5.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QTableWidget, 
                             QTableWidgetItem, QComboBox, QMessageBox, QHeaderView, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QCursor
from ..controller.EmployeeController import EmployeeController

class FormEmployee(QWidget):
    employeeDataChanged = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.controller = EmployeeController()
        self.initUI()
        self.showEmployeeList()

    def initUI(self):
        self.setWindowTitle("Employee Management")
        self.resize(900, 600)
        self.setStyleSheet("background-color: #fcf8f5;") 

        mainLayout = QVBoxLayout()
        mainLayout.setContentsMargins(30, 30, 30, 30)
        mainLayout.setSpacing(20)

        headerLayout = QHBoxLayout()
        title = QLabel("Employee Management"); title.setStyleSheet("font-size: 24px; font-weight: bold; color: #0f5132;")
        subtitle = QLabel("Manage staff data, roles, and access"); subtitle.setStyleSheet("font-size: 14px; color: #666; margin-top: 5px;")
        headerTextLayout = QVBoxLayout(); headerTextLayout.addWidget(title); headerTextLayout.addWidget(subtitle)
        headerLayout.addLayout(headerTextLayout); headerLayout.addStretch()
        mainLayout.addLayout(headerLayout)

        formCard = QFrame()
        formCard.setStyleSheet("QFrame { background-color: white; border-radius: 10px; border: 1px solid #e0e0e0; }")
        formLayout = QHBoxLayout(formCard); formLayout.setContentsMargins(20, 20, 20, 20); formLayout.setSpacing(15)

        self.inputUsername = QLineEdit(); self.inputUsername.setPlaceholderText("Username"); self.inputUsername.setStyleSheet(self.inputStyle())
        self.inputPassword = QLineEdit(); self.inputPassword.setPlaceholderText("Password"); self.inputPassword.setEchoMode(QLineEdit.Password); self.inputPassword.setStyleSheet(self.inputStyle())
        self.comboRole = QComboBox(); self.comboRole.addItems(["Cashier", "Manager"]); self.comboRole.setStyleSheet(self.inputStyle())
        self.btnAdd = QPushButton("+ Add Employee"); self.btnAdd.setCursor(QCursor(Qt.PointingHandCursor))
        self.btnAdd.setStyleSheet("QPushButton { background-color: #0f5132; color: white; padding: 10px 20px; border-radius: 5px; font-weight: bold; } QPushButton:hover { background-color: #0a3622; }")
        self.btnAdd.clicked.connect(self.inputEmployeeData)

        formLayout.addWidget(self.inputUsername); formLayout.addWidget(self.inputPassword)
        formLayout.addWidget(self.comboRole); formLayout.addWidget(self.btnAdd)
        mainLayout.addWidget(formCard)

        self.table = QTableWidget(); self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Username", "Role", "Action"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False); self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setDefaultSectionSize(50) 
        self.table.setStyleSheet("""
            QTableWidget { background-color: white; border: 1px solid #e0e0e0; border-radius: 5px; font-size: 14px; }
            QHeaderView::section { background-color: #0f5132; color: white; padding: 12px; font-weight: bold; border: none; }
            QTableWidget::item { padding-left: 10px; color: #333; border-bottom: 1px solid #f0f0f0; }
            QTableWidget::item:selected { background-color: #eef5f0; color: #0f5132; }
        """)
        mainLayout.addWidget(self.table)
        self.setLayout(mainLayout)

    def inputStyle(self):
        return "QLineEdit, QComboBox { border: 1px solid #ccc; border-radius: 5px; padding: 10px; background-color: #fafafa; font-size: 13px; } QLineEdit:focus, QComboBox:focus { border: 1px solid #0f5132; background-color: #fff; }"

    def inputEmployeeData(self):
        username = self.inputUsername.text()
        password = self.inputPassword.text()
        role = self.comboRole.currentText()
        success, message = self.controller.addEmployee(username, password, role)
        if success:
            QMessageBox.information(self, "Success", message)
            self.inputUsername.clear(); self.inputPassword.clear()
            self.showEmployeeList(); self.employeeDataChanged.emit()
        else:
            QMessageBox.warning(self, "Error", message)

    def showEmployeeList(self):
        employees = self.controller.getEmployeeList()
        self.table.setRowCount(len(employees))

        for row, emp in enumerate(employees):
            self.table.setItem(row, 0, QTableWidgetItem(str(emp.userId)))   
            self.table.setItem(row, 1, QTableWidgetItem(emp.username)) 
            
            roleItem = QTableWidgetItem(emp.role) 
            roleItem.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, 2, roleItem)
            
            btnContainer = QWidget()
            layoutBtn = QHBoxLayout(btnContainer)
            layoutBtn.setContentsMargins(10, 8, 10, 8)
            layoutBtn.setAlignment(Qt.AlignCenter)
            
            btnDelete = QPushButton("🗑️ Delete")
            btnDelete.setCursor(QCursor(Qt.PointingHandCursor))
            btnDelete.setStyleSheet("""
                QPushButton { background-color: #fee2e2; color: #991b1b; border: none; padding: 5px 12px; border-radius: 4px; font-weight: bold; font-size: 12px; min-height: 20px; min-width: 60px; }
                QPushButton:hover { background-color: #fecaca; }
            """)
            btnDelete.clicked.connect(lambda ch, userId=emp.userId: self.deleteEmployeeAction(userId))
            
            layoutBtn.addWidget(btnDelete)
            self.table.setCellWidget(row, 3, btnContainer)

    def deleteEmployeeAction(self, userId):
        confirm = QMessageBox.question(self, "Confirm", "Yakin ingin menghapus pegawai ini?", QMessageBox.Yes | QMessageBox.No)
        if confirm == QMessageBox.Yes:
            self.controller.deleteEmployee(userId)
            self.showEmployeeList()
            self.employeeDataChanged.emit()