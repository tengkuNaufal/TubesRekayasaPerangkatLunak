from src.controller.TransactionController import TransactionController
if __name__ == "__main__":
    import sys
    from PyQt5.QtWidgets import QApplication
    from src.view.TransactionView import TransactionView

    app = QApplication(sys.argv)

    view = TransactionView()
    controller = TransactionController(view)

    view.show()

    sys.exit(app.exec_())