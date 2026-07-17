from PyQt6.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout,
                              QHBoxLayout, QMessageBox, QInputDialog, QFrame, QSizePolicy)
from PyQt6.QtGui import QFont, QPixmap, QColor
from PyQt6.QtCore import Qt
import database


class LoginScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Neuropsychiatry Clinic - Login")
        self.setMinimumSize(900, 580)
        self.showMaximized()
        self.setup_ui()

    def setup_ui(self):
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        self.setLayout(main_layout)

        # ── LEFT PANEL ────────────────────────────────────────────────────────
        left = QFrame()
        left.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #122530, stop:1 #1a5276);
            }
        """)
        left.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        left_layout = QVBoxLayout(left)
        left_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignHCenter)
        left_layout.setSpacing(16)
        left_layout.setContentsMargins(50, 40, 50, 40)

        left_layout.addStretch()

        # Logo
        logo_lbl = QLabel()
        pix = QPixmap("assets/logo.png")
        logo_lbl.setPixmap(pix.scaled(150, 150, Qt.AspectRatioMode.KeepAspectRatio,
                                      Qt.TransformationMode.SmoothTransformation))
        logo_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_lbl.setStyleSheet("background: transparent;")
        left_layout.addWidget(logo_lbl)

        # Clinic name
        clinic_lbl = QLabel("Neuropsychiatry Clinic")
        clinic_lbl.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        clinic_lbl.setStyleSheet("color: white; background: transparent;")
        clinic_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        clinic_lbl.setWordWrap(True)
        left_layout.addWidget(clinic_lbl)

        # Divider
        div = QFrame()
        div.setFixedHeight(2)
        div.setStyleSheet("background-color: #2e86c1; border: none;")
        left_layout.addWidget(div)

        # Doctor name
        doc_lbl = QLabel("Dr. Sher Ayub Dawar")
        doc_lbl.setFont(QFont("Arial", 15, QFont.Weight.Bold))
        doc_lbl.setStyleSheet("color: #aed6f1; background: transparent;")
        doc_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_layout.addWidget(doc_lbl)

        # Qualifications
        for line in [
            "MBBS (KMC), MCPS (PSYCH), FCPS (PSYCH)",
            "Consultant Psychiatrist & Psychotherapist",
            "Incharge Psychiatry Unit — KGN Hospital Bannu",
        ]:
            ql = QLabel(line)
            ql.setFont(QFont("Arial", 9))
            ql.setStyleSheet("color: #7fb3d3; background: transparent;")
            ql.setAlignment(Qt.AlignmentFlag.AlignCenter)
            ql.setWordWrap(True)
            left_layout.addWidget(ql)

        left_layout.addStretch()

        # Bottom tag
        tag = QLabel("Clinic Management System")
        tag.setFont(QFont("Arial", 9))
        tag.setStyleSheet("color: #5d8aa8; background: transparent;")
        tag.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_layout.addWidget(tag)

        main_layout.addWidget(left, stretch=45)

        # ── RIGHT PANEL ───────────────────────────────────────────────────────
        right = QFrame()
        right.setStyleSheet("background-color: #f0f4f8;")
        right.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        right_layout = QVBoxLayout(right)
        right_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_layout.setContentsMargins(60, 40, 60, 40)
        right_layout.setSpacing(0)

        # Login card
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 14px;
                border: 1px solid #dce1e7;
            }
        """)
        card.setFixedWidth(400)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(36, 36, 36, 36)
        card_layout.setSpacing(16)

        # Card header
        login_title = QLabel("Welcome Back")
        login_title.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        login_title.setStyleSheet("color: #1a5276; border: none; background: transparent;")
        login_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(login_title)

        sub = QLabel("Sign in to your account")
        sub.setFont(QFont("Arial", 10))
        sub.setStyleSheet("color: #888; border: none; background: transparent;")
        sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(sub)

        card_layout.addSpacing(10)

        # Input field helper
        def make_input(placeholder, echo=False):
            frame = QFrame()
            frame.setStyleSheet("""
                QFrame {
                    background: #f8fafc;
                    border: 1.5px solid #dce1e7;
                    border-radius: 8px;
                }
                QFrame:hover { border: 1.5px solid #2e86c1; }
            """)
            frame.setFixedHeight(50)
            fl = QHBoxLayout(frame)
            fl.setContentsMargins(14, 0, 14, 0)
            inp = QLineEdit()
            inp.setPlaceholderText(placeholder)
            inp.setFont(QFont("Arial", 12))
            if echo:
                inp.setEchoMode(QLineEdit.EchoMode.Password)
            inp.setStyleSheet("""
                QLineEdit {
                    border: none;
                    background: transparent;
                    color: #1a1a1a;
                    font-size: 12px;
                }
            """)
            fl.addWidget(inp)
            return frame, inp

        # Username
        u_lbl = QLabel("Username")
        u_lbl.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        u_lbl.setStyleSheet("color: #1a5276; border: none; background: transparent;")
        card_layout.addWidget(u_lbl)
        u_frame, self.username_input = make_input("Enter your username")
        card_layout.addWidget(u_frame)

        # Password
        p_lbl = QLabel("Password")
        p_lbl.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        p_lbl.setStyleSheet("color: #1a5276; border: none; background: transparent;")
        card_layout.addWidget(p_lbl)
        p_frame, self.password_input = make_input("Enter your password", echo=True)
        card_layout.addWidget(p_frame)
        self.password_input.returnPressed.connect(self.handle_login)

        card_layout.addSpacing(6)

        # Login button
        self.login_btn = QPushButton("Login")
        self.login_btn.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.login_btn.setFixedHeight(46)
        self.login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_btn.setStyleSheet("""
            QPushButton { background-color: #1a5276; color: white;
                          border-radius: 8px; border: none; }
            QPushButton:hover { background-color: #2e86c1; }
        """)
        self.login_btn.clicked.connect(self.handle_login)
        card_layout.addWidget(self.login_btn)

        # Forgot password
        self.forgot_btn = QPushButton("Forgot / Reset Password")
        self.forgot_btn.setFont(QFont("Arial", 10))
        self.forgot_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.forgot_btn.setStyleSheet("""
            QPushButton { background: transparent; color: #2e86c1;
                          border: none; text-decoration: underline; }
            QPushButton:hover { color: #1a5276; }
        """)
        self.forgot_btn.clicked.connect(self.reset_password)
        card_layout.addWidget(self.forgot_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        # Quit button
        self.quit_btn = QPushButton("Quit Application")
        self.quit_btn.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        self.quit_btn.setFixedHeight(40)
        self.quit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.quit_btn.setStyleSheet("""
            QPushButton { background-color: transparent; color: #B22222;
                          border: 1.5px solid #B22222; border-radius: 8px; }
            QPushButton:hover { background-color: #B22222; color: white; }
        """)
        self.quit_btn.clicked.connect(self.close)
        card_layout.addWidget(self.quit_btn)

        right_layout.addWidget(card, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(right, stretch=55)

    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        if not username or not password:
            QMessageBox.warning(self, "Error", "Please enter username and password")
            return
        from ui.dashboard import Dashboard
        if database.check_user(username, password):
            self.dashboard = Dashboard()
            self.dashboard.show()
            self.close()
        else:
            QMessageBox.warning(self, "Error", "Invalid username or password")

    def reset_password(self):
        username, ok = QInputDialog.getText(self, "Reset Password", "Enter your username:")
        if not ok or not username:
            return

        # Choose method — PIN if available
        pin_available = database.has_pin(username)
        methods = ["Use Security Question"]
        if pin_available:
            methods.insert(0, "Use PIN (faster)")

        method, ok2 = QInputDialog.getItem(
            self, "Reset Method",
            "How would you like to verify your identity?",
            methods, 0, False
        )
        if not ok2:
            return

        if method == "Use PIN (faster)":
            pin, ok3 = QInputDialog.getText(
                self, "Enter PIN", "Enter your 4-digit PIN:",
                QLineEdit.EchoMode.Password
            )
            if not ok3 or not pin:
                return
            if not database.verify_pin(username, pin):
                QMessageBox.warning(self, "Error", "Wrong PIN")
                return
            new_password, ok4 = QInputDialog.getText(
                self, "New Password", "Enter new password:",
                QLineEdit.EchoMode.Password
            )
            if not ok4 or not new_password:
                return
            database.reset_password_with_pin(username, pin, new_password)
            QMessageBox.information(self, "Success", "Password reset successfully!")

        else:
            question = database.get_security_question(username)
            if not question:
                QMessageBox.warning(self, "Error", "Username not found")
                return
            answer, ok3 = QInputDialog.getText(self, "Security Question", question)
            if not ok3 or not answer:
                return
            new_password, ok4 = QInputDialog.getText(
                self, "New Password", "Enter new password:",
                QLineEdit.EchoMode.Password
            )
            if not ok4 or not new_password:
                return
            success = database.reset_password_with_security(username, answer, new_password)
            if success:
                QMessageBox.information(self, "Success", f"Password updated for '{username}'")
            else:
                QMessageBox.warning(self, "Error", "Wrong answer. Password not updated")

# ── Account Settings Dialog ───────────────────────────────────────────────────
class AccountSettingsDialog(QWidget):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.setWindowTitle("Account Settings")
        self.setFixedSize(480, 580)
        self.setWindowFlag(Qt.WindowType.Dialog)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Header
        header = QFrame()
        header.setStyleSheet("background-color: #1a5276;")
        header.setFixedHeight(56)
        hl = QVBoxLayout(header)
        hl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title = QLabel("Account Settings")
        title.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        title.setStyleSheet("color: white; background: transparent;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hl.addWidget(title)
        layout.addWidget(header)

        # Scrollable content
        from PyQt6.QtWidgets import QScrollArea
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: #f0f4f8;")
        content = QWidget()
        content.setStyleSheet("background: #f0f4f8;")
        cl = QVBoxLayout(content)
        cl.setContentsMargins(24, 20, 24, 20)
        cl.setSpacing(10)

        def section(text):
            lbl = QLabel(text)
            lbl.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            lbl.setStyleSheet("color: #1a5276; background: transparent;")
            return lbl

        def inp(placeholder, echo=False):
            i = QLineEdit()
            i.setPlaceholderText(placeholder)
            i.setFont(QFont("Arial", 11))
            if echo:
                i.setEchoMode(QLineEdit.EchoMode.Password)
            i.setStyleSheet("""
                QLineEdit { border: 1px solid #dce1e7; border-radius: 6px;
                             padding: 8px 12px; background: white; color: #1a1a1a; }
                QLineEdit:focus { border: 1.5px solid #1a5276; }
            """)
            return i

        def btn(text, color, hover):
            b = QPushButton(text)
            b.setFont(QFont("Arial", 10, QFont.Weight.Bold))
            b.setFixedHeight(38)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.setStyleSheet(f"QPushButton {{ background: {color}; color: white; border-radius: 6px; border: none; }}"
                            f"QPushButton:hover {{ background: {hover}; }}")
            return b

        def separator():
            s = QFrame(); s.setFixedHeight(1)
            s.setStyleSheet("background: #dce1e7;")
            return s

        # ── 1. Change Password ────────────────────────────────────────────────
        cl.addWidget(section("🔑  Change Password"))
        self.cur_pass  = inp("Current password", echo=True)
        self.new_pass  = inp("New password", echo=True)
        self.conf_pass = inp("Confirm new password", echo=True)
        for w in [self.cur_pass, self.new_pass, self.conf_pass]:
            cl.addWidget(w)
        b1 = btn("Update Password", "#1a5276", "#2e86c1")
        b1.clicked.connect(self.change_password)
        cl.addWidget(b1)

        cl.addWidget(separator())

        # ── 2. Set / Update PIN ───────────────────────────────────────────────
        pin_status = "✅ PIN set" if database.has_pin(self.username) else "⚠️ No PIN yet"
        cl.addWidget(section(f"🔐  Security PIN  ({pin_status})"))
        self.pin_pass = inp("Current password (to verify)", echo=True)
        self.new_pin  = inp("New 4-digit PIN", echo=True)
        self.new_pin.setMaxLength(4)
        cl.addWidget(self.pin_pass)
        cl.addWidget(self.new_pin)
        b2 = btn("Save PIN", "#2E8B57", "#27ae60")
        b2.clicked.connect(self.save_pin)
        cl.addWidget(b2)

        cl.addWidget(separator())

        # ── 3. Change Security Question ───────────────────────────────────────
        cl.addWidget(section("❓  Change Security Question"))
        self.sq_pass = inp("Current password (to verify)", echo=True)
        self.new_q   = inp("New security question")
        self.new_ans = inp("New answer", echo=True)
        for w in [self.sq_pass, self.new_q, self.new_ans]:
            cl.addWidget(w)
        b3 = btn("Update Security Question", "#4682B4", "#5b9bd5")
        b3.clicked.connect(self.change_security_question)
        cl.addWidget(b3)

        cl.addStretch()
        scroll.setWidget(content)
        layout.addWidget(scroll)

        # Close button
        close_btn = QPushButton("Close")
        close_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        close_btn.setFixedHeight(42)
        close_btn.setStyleSheet("QPushButton { background: #555; color: white; border: none; }"
                                "QPushButton:hover { background: #777; }")
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn)

    def change_password(self):
        cur  = self.cur_pass.text().strip()
        new  = self.new_pass.text().strip()
        conf = self.conf_pass.text().strip()
        if not all([cur, new, conf]):
            QMessageBox.warning(self, "Error", "Please fill all fields"); return
        if new != conf:
            QMessageBox.warning(self, "Error", "New passwords do not match"); return
        if len(new) < 4:
            QMessageBox.warning(self, "Error", "Password must be at least 4 characters"); return
        if not database.check_user(self.username, cur):
            QMessageBox.warning(self, "Error", "Current password is wrong"); return
        database.update_user_password(self.username, new)
        QMessageBox.information(self, "Success", "Password updated successfully!")
        self.cur_pass.clear(); self.new_pass.clear(); self.conf_pass.clear()

    def save_pin(self):
        pwd = self.pin_pass.text().strip()
        pin = self.new_pin.text().strip()
        if not pwd or not pin:
            QMessageBox.warning(self, "Error", "Please fill all fields"); return
        if not pin.isdigit() or len(pin) != 4:
            QMessageBox.warning(self, "Error", "PIN must be exactly 4 digits"); return
        if database.set_pin(self.username, pwd, pin):
            QMessageBox.information(self, "Success", "PIN saved successfully!")
            self.pin_pass.clear(); self.new_pin.clear()
        else:
            QMessageBox.warning(self, "Error", "Current password is wrong")

    def change_security_question(self):
        pwd = self.sq_pass.text().strip()
        q   = self.new_q.text().strip()
        ans = self.new_ans.text().strip()
        if not all([pwd, q, ans]):
            QMessageBox.warning(self, "Error", "Please fill all fields"); return
        if database.update_security_question(self.username, pwd, q, ans):
            QMessageBox.information(self, "Success", "Security question updated!")
            self.sq_pass.clear(); self.new_q.clear(); self.new_ans.clear()
        else:
            QMessageBox.warning(self, "Error", "Current password is wrong")