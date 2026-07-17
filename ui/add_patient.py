from PyQt6.QtWidgets import (QWidget, QLabel, QLineEdit, QTextEdit, QPushButton,
                              QVBoxLayout, QHBoxLayout, QMessageBox, QFrame, QScrollArea)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
import database
from datetime import datetime


class AddPatientScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(16, 16, 16, 16)
        outer_layout.setSpacing(12)

        # ── Page heading ──────────────────────────────────────────────────────
        heading = QLabel("Add New Patient")
        heading.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        outer_layout.addWidget(heading)

        # ── Card container ────────────────────────────────────────────────────
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #dce1e7;
                border-radius: 10px;
            }
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)

        # Card header bar
        header = QFrame()
        header.setStyleSheet("background-color: #1a5276; border-radius: 0px;")
        header.setFixedHeight(46)
        header_layout = QVBoxLayout(header)
        header_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_title = QLabel("Patient Information")
        header_title.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        header_title.setStyleSheet("color: white; border: none; background: transparent;")
        header_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(header_title)
        card_layout.addWidget(header)

        # Scrollable form area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: #f0f4f8;")

        form_widget = QWidget()
        form_widget.setStyleSheet("background-color: #f0f4f8;")
        form_layout = QVBoxLayout(form_widget)
        form_layout.setContentsMargins(24, 20, 24, 20)
        form_layout.setSpacing(14)

        def add_field(label_text, widget, height=None):
            """Creates a styled card for each field."""
            field_frame = QFrame()
            field_frame.setStyleSheet("""
                QFrame {
                    background: white;
                    border: 1px solid #dce1e7;
                    border-radius: 8px;
                }
            """)
            fl = QVBoxLayout(field_frame)
            fl.setContentsMargins(14, 8, 14, 10)
            fl.setSpacing(4)

            lbl = QLabel(label_text)
            lbl.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            lbl.setStyleSheet("color: #1a5276; border: none; background: transparent;")
            fl.addWidget(lbl)

            widget.setStyleSheet("""
                QLineEdit, QTextEdit {
                    border: none;
                    border-bottom: 1px solid #bbb;
                    background: transparent;
                    color: #1a1a1a;
                    font-size: 13px;
                    font-family: Arial;
                    padding: 3px 0;
                }
                QLineEdit:focus, QTextEdit:focus {
                    border-bottom: 2px solid #1a5276;
                }
            """)
            if height:
                widget.setFixedHeight(height)
            fl.addWidget(widget)
            form_layout.addWidget(field_frame)

        self.name_input     = QLineEdit()
        self.age_input      = QLineEdit()
        self.address_input  = QLineEdit()
        self.disease_input  = QLineEdit()
        self.medicines_input = QTextEdit()

        self.name_input.setFont(QFont("Arial", 13))
        self.age_input.setFont(QFont("Arial", 13))
        self.address_input.setFont(QFont("Arial", 13))
        self.disease_input.setFont(QFont("Arial", 13))
        self.medicines_input.setFont(QFont("Arial", 13))

        self.name_input.setPlaceholderText("Enter full name...")
        self.age_input.setPlaceholderText("Enter age...")
        self.address_input.setPlaceholderText("Enter address...")
        self.disease_input.setPlaceholderText("Enter diagnosis / disease...")
        self.medicines_input.setPlaceholderText("Enter medicines (one per line)...")

        add_field("Patient Name *", self.name_input)
        add_field("Age",            self.age_input)
        add_field("Address",        self.address_input)
        add_field("Disease / Diagnosis", self.disease_input)
        add_field("Medicines",      self.medicines_input, height=120)

        form_layout.addStretch()
        scroll.setWidget(form_widget)
        card_layout.addWidget(scroll)

        outer_layout.addWidget(card)

        # ── Buttons ───────────────────────────────────────────────────────────
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(12)

        self.submit_btn = QPushButton("Add Patient")
        self.submit_btn.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        self.submit_btn.setFixedHeight(44)
        self.submit_btn.setStyleSheet("""
            QPushButton { background-color: #1a5276; color: white;
                          border-radius: 8px; border: none; }
            QPushButton:hover { background-color: #2e86c1; }
        """)
        self.submit_btn.clicked.connect(self.add_patient)

        self.clear_btn = QPushButton("Clear Fields")
        self.clear_btn.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        self.clear_btn.setFixedHeight(44)
        self.clear_btn.setStyleSheet("""
            QPushButton { background-color: #B22222; color: white;
                          border-radius: 8px; border: none; }
            QPushButton:hover { background-color: #e74c3c; }
        """)
        self.clear_btn.clicked.connect(self.clear_fields)

        btn_layout.addWidget(self.submit_btn)
        btn_layout.addWidget(self.clear_btn)
        outer_layout.addLayout(btn_layout)

        self.setLayout(outer_layout)

    def add_patient(self):
        name      = self.name_input.text().strip()
        age       = self.age_input.text().strip()
        address   = self.address_input.text().strip()
        disease   = self.disease_input.text().strip()
        medicines = self.medicines_input.toPlainText().strip()
        visit_date = datetime.now().strftime("%Y-%m-%d")

        if not name:
            QMessageBox.warning(self, "Input Error", "Patient Name is required")
            return

        database.add_patient(name, age, address, disease, medicines, visit_date)
        QMessageBox.information(self, "Success", "Patient added successfully")
        self.clear_fields()

    def clear_fields(self):
        self.name_input.clear()
        self.age_input.clear()
        self.address_input.clear()
        self.disease_input.clear()
        self.medicines_input.clear()