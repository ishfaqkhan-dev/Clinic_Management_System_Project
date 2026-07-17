import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon
from ui.login import LoginScreen
import database

def main():
    # Initialize database and tables
    database.create_tables()

    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("assets/logo.png"))
    login_window = LoginScreen()
    login_window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()