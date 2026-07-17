from PyQt6.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,
                              QStackedWidget, QFrame, QSizePolicy, QTableWidget,
                              QTableWidgetItem, QMessageBox)
from PyQt6.QtGui import QPixmap, QFont, QColor
from PyQt6.QtCore import Qt, QTimer
from ui.add_patient import AddPatientScreen
from ui.view_patients import ViewPatientsScreen, ViewPatientDialog, EditPatientDialog
from ui.prescription import PrescriptionScreen
import database
from datetime import datetime

CLINIC_NAME = "Neuropsychiatry Clinic"


class Dashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{CLINIC_NAME} - Management System")
        self.setGeometry(100, 100, 1100, 680)
        self.setMinimumSize(900, 580)
        self.showMaximized()
        self.setup_ui()

    def setup_ui(self):
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        self.setLayout(main_layout)

        # ── Sidebar ───────────────────────────────────────────────────────────
        sidebar = QFrame()
        sidebar.setFixedWidth(215)
        sidebar.setStyleSheet("background-color: #1a3a4a;")
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_layout.setSpacing(0)
        sidebar_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # Logo block
        logo_frame = QFrame()
        logo_frame.setStyleSheet("background-color: #122530; padding: 18px 0 12px 0;")
        logo_fl = QVBoxLayout(logo_frame)
        logo_fl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_fl.setSpacing(6)

        logo_label = QLabel()
        pix = QPixmap("assets/logo.png")
        logo_label.setPixmap(pix.scaled(110, 110, Qt.AspectRatioMode.KeepAspectRatio,
                                        Qt.TransformationMode.SmoothTransformation))
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_fl.addWidget(logo_label)

        clinic_lbl = QLabel(CLINIC_NAME)
        clinic_lbl.setFont(QFont("Arial", 9, QFont.Weight.Bold))
        clinic_lbl.setStyleSheet("color: #aed6f1; background: transparent; padding: 0 10px;")
        clinic_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        clinic_lbl.setWordWrap(True)
        logo_fl.addWidget(clinic_lbl)
        sidebar_layout.addWidget(logo_frame)

        # Spacer
        spacer = QFrame()
        spacer.setFixedHeight(8)
        spacer.setStyleSheet("background: #1a3a4a;")
        sidebar_layout.addWidget(spacer)

        # Nav buttons
        nav_items = [
            ("🏠   Dashboard",     0),
            ("➕   Add Patient",   1),
            ("👥   View Patients", 2),
            ("📋   Prescription",  3),
        ]
        self.nav_buttons = []
        for label, idx in nav_items:
            btn = QPushButton(label)
            btn.setFont(QFont("Arial", 13))
            btn.setFixedHeight(52)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    color: #cce4f0;
                    background-color: #1e4560;
                    border: none;
                    text-align: left;
                    padding-left: 22px;
                    border-left: 4px solid transparent;
                    border-bottom: 1px solid #16384f;
                }
                QPushButton:hover {
                    background-color: #2471a3;
                    color: white;
                    border-left: 4px solid #5dade2;
                }
            """)
            sidebar_layout.addWidget(btn)
            self.nav_buttons.append(btn)

        sidebar_layout.addStretch()

        # Settings button at bottom
        self.btn_settings = QPushButton("⚙   Account Settings")
        self.btn_settings.setFont(QFont("Arial", 12))
        self.btn_settings.setFixedHeight(48)
        self.btn_settings.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_settings.setStyleSheet("""
            QPushButton {
                color: #aed6f1; background-color: #122530;
                border: none; text-align: left; padding-left: 22px;
                border-top: 1px solid #1a5276; font-size: 12px;
            }
            QPushButton:hover { background-color: #1a5276; color: white; }
        """)
        self.btn_settings.clicked.connect(self.open_settings)
        sidebar_layout.addWidget(self.btn_settings)

        # ── Stack ─────────────────────────────────────────────────────────────
        self.stack = QStackedWidget()
        self.dashboard_screen      = self._build_home()
        self.add_patient_screen    = AddPatientScreen()
        self.view_patients_screen  = ViewPatientsScreen()
        self.prescription_screen   = PrescriptionScreen()

        self.stack.addWidget(self.dashboard_screen)
        self.stack.addWidget(self.add_patient_screen)
        self.stack.addWidget(self.view_patients_screen)
        self.stack.addWidget(self.prescription_screen)

        self.nav_buttons[0].clicked.connect(lambda: self._switch(0))
        self.nav_buttons[1].clicked.connect(lambda: self._switch(1))
        self.nav_buttons[2].clicked.connect(lambda: self._switch(2))
        self.nav_buttons[3].clicked.connect(lambda: self._switch(3))

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.stack)

    def _switch(self, idx):
        if idx == 2:
            self.view_patients_screen.load_patients()
        if idx == 0:
            self._refresh_home()
        self.stack.setCurrentIndex(idx)

    def _get_stats(self):
        try:
            all_patients = database.get_all_patients()
            total = len(all_patients)
            from datetime import datetime, timedelta
            today     = datetime.now().strftime("%Y-%m-%d")
            week_ago  = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
            today_count = sum(1 for p in all_patients if p[6] == today)
            week_count  = sum(1 for p in all_patients if p[6] >= week_ago)
            today_patients = [p for p in all_patients if p[6] == today]
            return total, today_count, week_count, today_patients
        except Exception:
            return 0, 0, 0, []

    def _build_home(self):
        widget = QWidget()
        widget.setStyleSheet("background-color: #f0f4f8;")
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(28, 22, 28, 22)
        layout.setSpacing(18)

        # ── Welcome banner ────────────────────────────────────────────────────
        banner = QFrame()
        banner.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #1a5276, stop:1 #2e86c1);
                border-radius: 12px;
            }
        """)
        banner.setFixedHeight(115)
        bl = QHBoxLayout(banner)
        bl.setContentsMargins(20, 0, 24, 0)
        bl.setSpacing(0)

        # Logo centered in its own fixed area
        logo_box = QFrame()
        logo_box.setFixedSize(90, 90)
        logo_box.setStyleSheet("background: transparent; border: none;")
        ll = QVBoxLayout(logo_box)
        ll.setContentsMargins(0, 0, 0, 0)
        ll.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ban_logo = QLabel()
        ban_pix  = QPixmap("assets/logo.png")
        ban_logo.setPixmap(ban_pix.scaled(78, 78, Qt.AspectRatioMode.KeepAspectRatio,
                                          Qt.TransformationMode.SmoothTransformation))
        ban_logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ban_logo.setStyleSheet("background: transparent; border: none;")
        ll.addWidget(ban_logo)
        bl.addWidget(logo_box)
        bl.addSpacing(18)

        # Text
        txt_col = QVBoxLayout()
        txt_col.setSpacing(4)
        txt_col.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        welcome_lbl = QLabel(f"Welcome to {CLINIC_NAME}")
        welcome_lbl.setFont(QFont("Arial", 17, QFont.Weight.Bold))
        welcome_lbl.setStyleSheet("color: white; background: transparent;")
        sub_lbl = QLabel("Dr. Sher Ayub Dawar  |  Consultant Psychiatrist & Psychotherapist")
        sub_lbl.setFont(QFont("Arial", 10))
        sub_lbl.setStyleSheet("color: #aed6f1; background: transparent;")
        txt_col.addWidget(welcome_lbl)
        txt_col.addWidget(sub_lbl)
        bl.addLayout(txt_col)
        bl.addStretch()

        # Date + live clock
        dt_col = QVBoxLayout()
        dt_col.setAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight)
        dt_col.setSpacing(2)

        self.date_lbl = QLabel(datetime.now().strftime("%A, %d %B %Y"))
        self.date_lbl.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.date_lbl.setStyleSheet("color: white; background: transparent;")
        self.date_lbl.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.time_lbl = QLabel()
        self.time_lbl.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        self.time_lbl.setStyleSheet("color: #aed6f1; background: transparent;")
        self.time_lbl.setAlignment(Qt.AlignmentFlag.AlignRight)
        self._tick()

        # Live timer
        self.clock_timer = QTimer()
        self.clock_timer.timeout.connect(self._tick)
        self.clock_timer.start(1000)

        dt_col.addWidget(self.date_lbl)
        dt_col.addWidget(self.time_lbl)
        bl.addLayout(dt_col)

        layout.addWidget(banner)

        # ── Stats cards ───────────────────────────────────────────────────────
        self.stats_row = QHBoxLayout()
        self.stats_row.setSpacing(16)
        layout.addLayout(self.stats_row)

        # ── Quick actions ─────────────────────────────────────────────────────
        qa_label = QLabel("Quick Actions")
        qa_label.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        qa_label.setStyleSheet("color: #1a5276;")
        layout.addWidget(qa_label)

        actions_row = QHBoxLayout()
        actions_row.setSpacing(14)
        for txt, col, hover, idx in [
            ("➕  Add New Patient",   "#2E8B57", "#27ae60", 1),
            ("👥  View All Patients", "#1a5276", "#2e86c1", 2),
            ("📋  New Prescription",  "#8B4513", "#a0522d", 3),
        ]:
            btn = QPushButton(txt)
            btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            btn.setFixedHeight(48)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet(f"""
                QPushButton {{ background-color: {col}; color: white;
                               border-radius: 10px; border: none; }}
                QPushButton:hover {{ background-color: {hover}; }}
            """)
            btn.clicked.connect(lambda checked, i=idx: self._switch(i))
            actions_row.addWidget(btn)
        layout.addLayout(actions_row)

        # ── Today's patients table ────────────────────────────────────────────
        today_lbl = QLabel("Today's Patients")
        today_lbl.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        today_lbl.setStyleSheet("color: #1a5276;")
        layout.addWidget(today_lbl)

        self.today_table = QTableWidget()
        self.today_table.setColumnCount(7)
        self.today_table.setHorizontalHeaderLabels(
            ["ID", "Name", "Age", "Address", "Disease", "Medicines", "Actions"])
        self.today_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.today_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.today_table.verticalHeader().setDefaultSectionSize(44)
        self.today_table.setShowGrid(False)
        self.today_table.setAlternatingRowColors(True)
        self.today_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #dce1e7; border-radius: 8px;
                background: white; alternate-background-color: #f5f8fc;
            }
            QHeaderView::section {
                background-color: #1a5276; color: white;
                font-weight: bold; font-size: 11px;
                padding: 7px 6px; border: none;
            }
            QTableWidget::item {
                padding: 5px 8px; color: #1a1a1a;
                border-bottom: 1px solid #eaeef2;
            }
            QTableWidget::item:selected {
                background-color: #d6eaf8; color: #1a5276;
            }
        """)
        self.today_table.setColumnWidth(0, 40)
        self.today_table.setColumnWidth(2, 45)
        self.today_table.setColumnWidth(3, 90)
        self.today_table.setColumnWidth(6, 185)
        self.today_table.horizontalHeader().setSectionResizeMode(
            1, self.today_table.horizontalHeader().ResizeMode.Stretch)
        self.today_table.horizontalHeader().setSectionResizeMode(
            4, self.today_table.horizontalHeader().ResizeMode.Stretch)
        self.today_table.horizontalHeader().setSectionResizeMode(
            5, self.today_table.horizontalHeader().ResizeMode.Stretch)
        layout.addWidget(self.today_table)

        self._build_stats_cards()
        self._load_today_table()

        return widget

    def _tick(self):
        self.time_lbl.setText(datetime.now().strftime("%I:%M:%S %p"))

    def _build_stats_cards(self):
        while self.stats_row.count():
            item = self.stats_row.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        total, today_count, week_count, _ = self._get_stats()
        cards = [
            ("👤", "Total Patients",    str(total),       "#1a5276", "#d6eaf8"),
            ("📅", "Visited Today",     str(today_count), "#1e8449", "#d5f5e3"),
            ("📆", "Visited This Week", str(week_count),  "#7d6608", "#fef9e7"),
        ]
        for icon, title, value, text_col, bg_col in cards:
            card = QFrame()
            card.setStyleSheet("QFrame { background: white; border-radius: 12px; border: 1px solid #dce1e7; }")
            card.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            card.setFixedHeight(100)
            cl = QHBoxLayout(card)
            cl.setContentsMargins(18, 0, 18, 0)

            icon_frame = QFrame()
            icon_frame.setFixedSize(52, 52)
            icon_frame.setStyleSheet(f"QFrame {{ background: {bg_col}; border-radius: 26px; border: none; }}")
            ifl = QVBoxLayout(icon_frame)
            ifl.setContentsMargins(0, 0, 0, 0)
            il = QLabel(icon)
            il.setFont(QFont("Arial", 20))
            il.setAlignment(Qt.AlignmentFlag.AlignCenter)
            il.setStyleSheet("background: transparent; border: none;")
            ifl.addWidget(il)
            cl.addWidget(icon_frame)
            cl.addSpacing(12)

            tv = QVBoxLayout()
            tv.setSpacing(2)
            nl = QLabel(value)
            nl.setFont(QFont("Arial", 24, QFont.Weight.Bold))
            nl.setStyleSheet(f"color: {text_col}; border: none; background: transparent;")
            tl = QLabel(title)
            tl.setFont(QFont("Arial", 10))
            tl.setStyleSheet("color: #666; border: none; background: transparent;")
            tv.addWidget(nl)
            tv.addWidget(tl)
            cl.addLayout(tv)
            cl.addStretch()
            self.stats_row.addWidget(card)

    def _load_today_table(self):
        _, _, _, today_patients = self._get_stats()
        self.today_table.setRowCount(0)

        if not today_patients:
            self.today_table.setRowCount(1)
            no_item = QTableWidgetItem("No patients visited today")
            no_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            no_item.setForeground(QColor("#999"))
            self.today_table.setItem(0, 0, no_item)
            self.today_table.setSpan(0, 0, 1, 7)
            return

        for row_data in today_patients:
            row = self.today_table.rowCount()
            self.today_table.insertRow(row)
            for col, data in enumerate(row_data):
                item = QTableWidgetItem(str(data))
                item.setForeground(QColor("#1a1a1a"))
                item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
                self.today_table.setItem(row, col, item)

            # Action buttons
            btn_widget = QWidget()
            btn_l = QHBoxLayout(btn_widget)
            btn_l.setContentsMargins(4, 4, 4, 4)
            btn_l.setSpacing(4)

            for label, color, hover in [
                ("View",   "#1a5276", "#2e86c1"),
                ("Update", "#4682B4", "#5b9bd5"),
                ("Delete", "#B22222", "#e74c3c"),
            ]:
                b = QPushButton(label)
                b.setFixedHeight(28)
                b.setStyleSheet(f"""
                    QPushButton {{ background: {color}; color: white;
                                   border-radius: 4px; font-size: 10px;
                                   font-weight: bold; padding: 0 8px; border: none; }}
                    QPushButton:hover {{ background: {hover}; }}
                """)
                if label == "View":
                    b.clicked.connect(lambda checked, p=row_data: ViewPatientDialog(p).exec())
                elif label == "Update":
                    b.clicked.connect(lambda checked, p=row_data: self._update_patient(p))
                else:
                    b.clicked.connect(lambda checked, p=row_data: self._delete_patient(p))
                btn_l.addWidget(b)

            self.today_table.setCellWidget(row, 6, btn_widget)

    def _update_patient(self, patient_data):
        dialog = EditPatientDialog(patient_data)
        if dialog.exec():
            nd = dialog.get_data()
            database.update_patient(patient_data[0], nd[0], nd[1], nd[2], nd[3], nd[4], nd[5])
            QMessageBox.information(self, "Success", "Patient updated successfully")
            self._refresh_home()

    def _delete_patient(self, patient_data):
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Delete patient: {patient_data[1]}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            database.delete_patient(patient_data[0])
            self._refresh_home()

    def _refresh_home(self):
        self._build_stats_cards()
        self._load_today_table()

    def open_settings(self):
        from ui.login import AccountSettingsDialog
        self.settings_dialog = AccountSettingsDialog("admin")
        self.settings_dialog.show()

    def open_view_patients(self):
        self.view_patients_screen.load_patients()
        self.stack.setCurrentIndex(2)