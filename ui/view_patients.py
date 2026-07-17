from PyQt6.QtWidgets import (QWidget, QLabel, QLineEdit, QTextEdit, QPushButton,
                              QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
                              QMessageBox, QDialog, QFrame, QScrollArea, QSizePolicy)
from PyQt6.QtGui import QFont, QColor
from PyQt6.QtCore import Qt
import database


# ─── Shared styled field builder ──────────────────────────────────────────────
def make_field_card(label, value, multiline=False, editable=False):
    """Returns a QFrame card with label + value (read-only or editable)."""
    frame = QFrame()
    frame.setStyleSheet("""
        QFrame {
            background: white;
            border: 1px solid #dce1e7;
            border-radius: 8px;
        }
    """)
    fl = QVBoxLayout(frame)
    fl.setContentsMargins(14, 8, 14, 8)
    fl.setSpacing(4)

    lbl = QLabel(label)
    lbl.setFont(QFont("Arial", 8, QFont.Weight.Bold))
    lbl.setStyleSheet("color: #1a5276; border: none; background: transparent;")
    fl.addWidget(lbl)

    if multiline:
        widget = QTextEdit()
        widget.setPlainText(str(value))
        widget.setReadOnly(not editable)
        widget.setFixedHeight(110)
        widget.setStyleSheet("""
            QTextEdit {
                border: none;
                background: transparent;
                color: #222;
                font-size: 11px;
                font-family: Arial;
            }
        """)
    else:
        if editable:
            widget = QLineEdit(str(value))
            widget.setStyleSheet("""
                QLineEdit {
                    border: none;
                    border-bottom: 1px solid #bbb;
                    background: transparent;
                    color: #222;
                    font-size: 11px;
                    font-family: Arial;
                    padding: 2px 0;
                }
            """)
        else:
            widget = QLabel(str(value))
            widget.setFont(QFont("Arial", 11))
            widget.setStyleSheet("color: #222; border: none; background: transparent;")
            widget.setWordWrap(True)

    fl.addWidget(widget)
    return frame, widget


# ─── View Record Dialog ────────────────────────────────────────────────────────
class ViewPatientDialog(QDialog):
    def __init__(self, patient_data):
        super().__init__()
        self.setWindowTitle(f"Patient Record — {patient_data[1]}")
        self.setFixedSize(500, 600)
        self.patient_data = patient_data
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        # Header
        header = QFrame()
        header.setStyleSheet("background-color: #1a5276;")
        header.setFixedHeight(58)
        hl = QVBoxLayout(header)
        hl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title = QLabel("Patient Record")
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        title.setStyleSheet("color: white;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hl.addWidget(title)
        layout.addWidget(header)

        # ID bar
        id_bar = QFrame()
        id_bar.setStyleSheet("background-color: #2e86c1; padding: 5px 14px;")
        id_bar.setFixedHeight(30)
        id_l = QHBoxLayout(id_bar)
        id_l.setContentsMargins(14, 0, 14, 0)
        id_label = QLabel(f"Patient ID:  {self.patient_data[0]}")
        id_label.setFont(QFont("Arial", 9, QFont.Weight.Bold))
        id_label.setStyleSheet("color: white; border: none;")
        id_l.addWidget(id_label)
        layout.addWidget(id_bar)

        # Scrollable fields
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: #f0f4f8;")

        content = QWidget()
        content.setStyleSheet("background-color: #f0f4f8;")
        cl = QVBoxLayout(content)
        cl.setContentsMargins(16, 14, 16, 14)
        cl.setSpacing(10)

        fields = [
            ("Name",       self.patient_data[1], False),
            ("Age",        self.patient_data[2], False),
            ("Address",    self.patient_data[3], False),
            ("Disease",    self.patient_data[4], False),
            ("Medicines",  self.patient_data[5], True),
            ("Visit Date", self.patient_data[6], False),
        ]
        for label, value, multi in fields:
            card, _ = make_field_card(label, value, multiline=multi, editable=False)
            cl.addWidget(card)

        cl.addStretch()
        scroll.setWidget(content)
        layout.addWidget(scroll)

        # Close button
        close_btn = QPushButton("Close")
        close_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        close_btn.setFixedHeight(42)
        close_btn.setStyleSheet("""
            QPushButton { background-color: #1a5276; color: white; border: none; }
            QPushButton:hover { background-color: #2e86c1; }
        """)
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)

        self.setLayout(layout)


# ─── Edit Dialog (styled like View) ───────────────────────────────────────────
class EditPatientDialog(QDialog):
    def __init__(self, patient_data):
        super().__init__()
        self.setWindowTitle(f"Edit Patient — {patient_data[1]}")
        self.setFixedSize(500, 620)
        self.patient_data = patient_data
        self.widgets = {}
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        # Header
        header = QFrame()
        header.setStyleSheet("background-color: #4682B4;")
        header.setFixedHeight(58)
        hl = QVBoxLayout(header)
        hl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title = QLabel("Edit Patient Record")
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        title.setStyleSheet("color: white;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hl.addWidget(title)
        layout.addWidget(header)

        # ID bar
        id_bar = QFrame()
        id_bar.setStyleSheet("background-color: #5b9bd5; padding: 5px 14px;")
        id_bar.setFixedHeight(30)
        id_l = QHBoxLayout(id_bar)
        id_l.setContentsMargins(14, 0, 14, 0)
        id_label = QLabel(f"Patient ID:  {self.patient_data[0]}")
        id_label.setFont(QFont("Arial", 9, QFont.Weight.Bold))
        id_label.setStyleSheet("color: white; border: none;")
        id_l.addWidget(id_label)
        layout.addWidget(id_bar)

        # Scrollable editable fields
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: #f0f4f8;")

        content = QWidget()
        content.setStyleSheet("background-color: #f0f4f8;")
        cl = QVBoxLayout(content)
        cl.setContentsMargins(16, 14, 16, 14)
        cl.setSpacing(10)

        fields = [
            ("Name",       self.patient_data[1], False),
            ("Age",        self.patient_data[2], False),
            ("Address",    self.patient_data[3], False),
            ("Disease",    self.patient_data[4], False),
            ("Medicines",  self.patient_data[5], True),
            ("Visit Date", self.patient_data[6], False),
        ]
        for label, value, multi in fields:
            card, widget = make_field_card(label, value, multiline=multi, editable=True)
            cl.addWidget(card)
            self.widgets[label] = widget

        cl.addStretch()
        scroll.setWidget(content)
        layout.addWidget(scroll)

        # Save / Cancel buttons
        btn_row = QFrame()
        btn_row.setStyleSheet("background: #f0f4f8; border-top: 1px solid #dce1e7;")
        btn_row.setFixedHeight(56)
        br = QHBoxLayout(btn_row)
        br.setContentsMargins(16, 8, 16, 8)
        br.setSpacing(12)

        save_btn = QPushButton("Save Changes")
        save_btn.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        save_btn.setStyleSheet("""
            QPushButton { background-color: #2E8B57; color: white;
                          border-radius: 6px; padding: 8px 20px; }
            QPushButton:hover { background-color: #27ae60; }
        """)
        save_btn.clicked.connect(self.accept)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFont(QFont("Arial", 10))
        cancel_btn.setStyleSheet("""
            QPushButton { background-color: #B22222; color: white;
                          border-radius: 6px; padding: 8px 20px; }
            QPushButton:hover { background-color: #e74c3c; }
        """)
        cancel_btn.clicked.connect(self.reject)

        br.addStretch()
        br.addWidget(save_btn)
        br.addWidget(cancel_btn)
        layout.addWidget(btn_row)

        self.setLayout(layout)

    def get_data(self):
        def val(key, multi=False):
            w = self.widgets[key]
            return w.toPlainText() if multi else w.text()
        return (
            val("Name"),
            val("Age"),
            val("Address"),
            val("Disease"),
            val("Medicines", multi=True),
            val("Visit Date"),
        )


# ─── Main ViewPatientsScreen ──────────────────────────────────────────────────
class ViewPatientsScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.selected_id = None
        self.setup_ui()
        self.load_patients()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        heading = QLabel("View / Update / Delete Patients")
        heading.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(heading)

        # Search bar
        search_layout = QHBoxLayout()
        search_layout.setSpacing(8)
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by ID, Name or Disease...")
        self.search_input.setFont(QFont("Arial", 11))
        self.search_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #bbb; border-radius: 6px;
                padding: 7px 12px; background: white; color: black;
            }
        """)
        self.search_btn = QPushButton("Search")
        self.search_btn.setFont(QFont("Arial", 11))
        self.search_btn.setStyleSheet("""
            QPushButton { background-color: #1a5276; color: white;
                          border-radius: 6px; padding: 7px 18px; }
            QPushButton:hover { background-color: #2e86c1; }
        """)
        self.search_btn.clicked.connect(self.search_patient)
        self.search_input.returnPressed.connect(self.search_patient)

        show_all_btn = QPushButton("Show All")
        show_all_btn.setFont(QFont("Arial", 11))
        show_all_btn.setStyleSheet("""
            QPushButton { background-color: #555; color: white;
                          border-radius: 6px; padding: 7px 14px; }
            QPushButton:hover { background-color: #777; }
        """)
        show_all_btn.clicked.connect(self.load_patients)

        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_btn)
        search_layout.addWidget(show_all_btn)
        layout.addLayout(search_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Name", "Age", "Address", "Disease", "Medicines", "Visit Date", "Actions"]
        )
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.verticalHeader().setDefaultSectionSize(48)  # row height with padding
        self.table.setShowGrid(False)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #dce1e7;
                border-radius: 8px;
                background: white;
                alternate-background-color: #f5f8fc;
                gridline-color: transparent;
            }
            QHeaderView::section {
                background-color: #1a5276;
                color: white;
                font-weight: bold;
                font-size: 11px;
                padding: 8px 6px;
                border: none;
            }
            QTableWidget::item {
                padding: 6px 8px;
                border-bottom: 1px solid #eaeef2;
                color: #1a1a1a;
            }
            QTableWidget::item:selected {
                background-color: #d6eaf8;
                color: #1a5276;
            }
        """)
        self.table.setColumnWidth(0, 45)
        self.table.setColumnWidth(2, 45)
        self.table.setColumnWidth(3, 90)
        self.table.setColumnWidth(6, 90)
        self.table.setColumnWidth(7, 190)
        # Stretch Name, Disease, Medicines columns to fill remaining space
        self.table.horizontalHeader().setSectionResizeMode(1, self.table.horizontalHeader().ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(4, self.table.horizontalHeader().ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(5, self.table.horizontalHeader().ResizeMode.Stretch)
        self.table.horizontalHeader().setStretchLastSection(False)
        layout.addWidget(self.table)

        self.setLayout(layout)

    def _populate_table(self, patients):
        self.table.setRowCount(0)
        for row_data in patients:
            row = self.table.rowCount()
            self.table.insertRow(row)
            for col, data in enumerate(row_data):
                item = QTableWidgetItem(str(data))
                item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
                item.setForeground(QColor("#1a1a1a"))
                self.table.setItem(row, col, item)

            # Action buttons cell
            btn_widget = QWidget()
            btn_layout = QHBoxLayout(btn_widget)
            btn_layout.setContentsMargins(4, 4, 4, 4)
            btn_layout.setSpacing(4)

            view_btn = QPushButton("View")
            view_btn.setFixedHeight(30)
            view_btn.setStyleSheet("""
                QPushButton { background-color: #1a5276; color: white;
                              border-radius: 4px; font-size: 10px; font-weight: bold; padding: 0 8px;}
                QPushButton:hover { background-color: #2e86c1; }
            """)
            view_btn.clicked.connect(lambda checked, p=row_data: self.view_patient(p))

            edit_btn = QPushButton("Update")
            edit_btn.setFixedHeight(30)
            edit_btn.setStyleSheet("""
                QPushButton { background-color: #4682B4; color: white;
                              border-radius: 4px; font-size: 10px; font-weight: bold; padding: 0 8px;}
                QPushButton:hover { background-color: #5b9bd5; }
            """)
            edit_btn.clicked.connect(lambda checked, p=row_data: self.update_patient(p))

            del_btn = QPushButton("Delete")
            del_btn.setFixedHeight(30)
            del_btn.setStyleSheet("""
                QPushButton { background-color: #B22222; color: white;
                              border-radius: 4px; font-size: 10px; font-weight: bold; padding: 0 8px;}
                QPushButton:hover { background-color: #e74c3c; }
            """)
            del_btn.clicked.connect(lambda checked, p=row_data: self.delete_patient(p))

            btn_layout.addWidget(view_btn)
            btn_layout.addWidget(edit_btn)
            btn_layout.addWidget(del_btn)
            self.table.setCellWidget(row, 7, btn_widget)

    def load_patients(self):
        self._populate_table(database.get_all_patients())

    def search_patient(self):
        keyword = self.search_input.text().strip().lower()
        results = [
            r for r in database.get_all_patients()
            if keyword == str(r[0])
            or keyword in str(r[1]).lower()
            or keyword in str(r[4]).lower()
        ]
        self._populate_table(results)

    def view_patient(self, patient_data):
        ViewPatientDialog(patient_data).exec()

    def update_patient(self, patient_data):
        dialog = EditPatientDialog(patient_data)
        if dialog.exec():
            new_data = dialog.get_data()
            database.update_patient(
                patient_data[0],
                new_data[0], new_data[1], new_data[2],
                new_data[3], new_data[4], new_data[5]
            )
            QMessageBox.information(self, "Success", "Patient updated successfully")
            self.load_patients()

    def delete_patient(self, patient_data):
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete patient:\n{patient_data[1]}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            database.delete_patient(patient_data[0])
            self.load_patients()