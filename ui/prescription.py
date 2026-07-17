from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QTextEdit, QPushButton, QVBoxLayout, QMessageBox, QFileDialog
from PyQt6.QtGui import QFont, QTextCursor, QTextDocument
from PyQt6.QtPrintSupport import QPrinter, QPrintDialog
from PyQt6.QtCore import Qt, QSizeF
import database
from datetime import datetime
import os


class PrescriptionScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.selected_patient_id = None
        self.current_patient = None
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(10)

        heading = QLabel("Prescription Generator")
        heading.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(heading)

        # Patient ID input
        self.patient_id_input = QLineEdit()
        self.patient_id_input.setPlaceholderText("Enter Patient ID")
        self.patient_id_input.setFont(QFont("Arial", 12))
        self.patient_id_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #bbb; border-radius: 6px;
                padding: 8px 12px; background: white; color: #1a1a1a;
            }
        """)
        self.patient_id_input.returnPressed.connect(self.load_patient)
        layout.addWidget(self.patient_id_input)

        self.load_btn = QPushButton("Load Patient")
        self.load_btn.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.load_btn.setFixedHeight(42)
        self.load_btn.setStyleSheet("""
            QPushButton { background-color: #1a5276; color: white;
                          border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #2e86c1; }
        """)
        self.load_btn.clicked.connect(self.load_patient)
        layout.addWidget(self.load_btn)

        self.prescription_text = QTextEdit()
        self.prescription_text.setFont(QFont("Arial", 12))
        self.prescription_text.setReadOnly(True)
        self.prescription_text.setStyleSheet("""
            QTextEdit {
                border: 1px solid #dce1e7;
                border-radius: 8px;
                background: white;
            }
        """)
        layout.addWidget(self.prescription_text)

        self.print_btn = QPushButton("Print Prescription")
        self.print_btn.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.print_btn.setFixedHeight(42)
        self.print_btn.setStyleSheet("""
            QPushButton { background-color: #2E8B57; color: white;
                          border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #27ae60; }
        """)
        self.print_btn.clicked.connect(self.print_prescription)
        layout.addWidget(self.print_btn)

        self.pdf_btn = QPushButton("Save as PDF")
        self.pdf_btn.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.pdf_btn.setFixedHeight(42)
        self.pdf_btn.setStyleSheet("""
            QPushButton { background-color: #4682B4; color: white;
                          border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #5b9bd5; }
        """)
        self.pdf_btn.clicked.connect(self.save_pdf)
        layout.addWidget(self.pdf_btn)

        self.setLayout(layout)

    def load_patient(self):
        pid = self.patient_id_input.text().strip()
        if not pid.isdigit():
            QMessageBox.warning(self, "Error", "Please enter a valid Patient ID")
            return
        patient = database.get_patient_by_id(int(pid))
        if not patient:
            QMessageBox.warning(self, "Error", "Patient not found")
            return
        self.selected_patient_id = int(pid)
        self.current_patient = patient
        self.create_prescription(patient)

    def _build_preview_html(self, patient):
        medicines_html = "<br>".join(patient[5].splitlines())
        visit_date = patient[6] if patient[6] else datetime.now().strftime("%d/%m/%Y")
        return f"""
<html><body style="margin:0;padding:0;font-family:Arial,sans-serif;">
<table width="100%" border="2" cellpadding="0" cellspacing="0"
       style="border-color:#1a5276;border-collapse:collapse;">
<tr><td style="padding:0;vertical-align:top;">
  <table width="100%" cellpadding="5" cellspacing="0" style="background-color:#1a5276;">
    <tr><td style="text-align:center;">
      <span style="color:white;font-size:11pt;font-style:italic;">&#10022; Neuropsychiatry Clinic &#10022;</span>
    </td></tr>
  </table>
  <table width="100%" cellpadding="8" cellspacing="0">
    <tr>
      <td width="90" valign="middle" style="padding-left:10px;text-align:center;">
        <img src="assets/logo.png" width="75" height="75" style="border-radius:50%;border:2px solid #1a5276;" onerror="this.style.display='none'"/>
      </td>
      <td valign="middle" style="text-align:center;">
        <p style="margin:2px 0;font-size:20pt;font-weight:bold;color:#1a5276;">Dr. Sher Ayub Dawar</p>
        <p style="margin:0;font-size:8.5pt;color:#333;">MBBS (KMC), MCPS (PSYCH), FCPS (PSYCH), CHPE</p>
        <p style="margin:0;font-size:8pt;color:#333;">Certified in Child &amp; Adolescent Mental Health (KEMU)</p>
        <p style="margin:0;font-size:8pt;color:#333;">Certified in Cognitive Behaviour Therapy (KMU)</p>
        <p style="margin:0;font-size:8pt;color:#333;">Certified in Electroencephalography (ILAE)</p>
        <p style="margin:3px 0 0 0;font-size:9.5pt;font-weight:bold;color:#c0392b;">CONSULTANT PSYCHIATRIST | PSYCHOTHERAPIST</p>
        <p style="margin:0;font-size:8pt;color:#555;">Incharge Psychiatry Unit KGN Hospital Bannu</p>
      </td>
      <td width="90"></td>
    </tr>
  </table>
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr><td style="background-color:#1a5276;height:4px;"></td></tr>
  </table>
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr valign="top">
      <td width="38%" style="background-color:#fefae0;border-right:2px solid #1a5276;padding:15px;">
        <table width="100%" cellpadding="4" cellspacing="0">
          <tr>
            <td style="font-size:10pt;color:#1a5276;width:50px;"><b>ID:</b></td>
            <td style="font-size:10pt;color:#111111;border-bottom:1px solid #aaa;">{patient[0]}</td>
          </tr>
          <tr><td colspan="2" style="height:5px;"></td></tr>
          <tr>
            <td style="font-size:10pt;color:#1a5276;"><b>Name:</b></td>
            <td style="font-size:10pt;color:#111111;border-bottom:1px solid #aaa;">{patient[1]}</td>
          </tr>
          <tr><td colspan="2" style="height:5px;"></td></tr>
          <tr>
            <td style="font-size:10pt;color:#1a5276;"><b>Age:</b></td>
            <td style="font-size:10pt;color:#111111;border-bottom:1px solid #aaa;">{patient[2]}</td>
          </tr>
          <tr><td colspan="2" style="height:5px;"></td></tr>
          <tr>
            <td style="font-size:10pt;color:#1a5276;"><b>Date:</b></td>
            <td style="font-size:10pt;color:#111111;border-bottom:1px solid #aaa;">{visit_date}</td>
          </tr>
        </table>
        <hr style="border:none;border-top:1px solid #cccccc;margin:10px 0;"/>
        <p style="font-size:9.5pt;color:#1a5276;margin:0 0 4px 0;"><b>Diagnosis:</b></p>
        <p style="font-size:10pt;margin:0;color:#111111;line-height:1.8;">{patient[4]}</p>
      </td>
      <td style="padding:15px;vertical-align:top;">
        <p style="font-size:28pt;font-weight:bold;color:#c0392b;margin:0;font-family:'Times New Roman',serif;">R<sub style="font-size:16pt;">x</sub></p>
        <hr style="border-color:#c0392b;"/>
        <p style="font-size:11pt;line-height:2.2;margin:0;color:black;">{medicines_html}</p>
      </td>
    </tr>
  </table>
  <table width="100%" cellpadding="5" cellspacing="0" style="background-color:#c0392b;">
    <tr><td style="text-align:center;color:white;font-size:9pt;font-weight:bold;">Not Valid For Medical Legal Use</td></tr>
  </table>
  <table width="100%" cellpadding="6" cellspacing="0" style="background-color:#1a5276;">
    <tr><td style="text-align:center;color:white;font-size:8pt;">
      Address: Bulbul Medical Center, Link Road Chowk, Township Hangu<br/>
      Contact: 0335-9695946 | 0331-3033330
    </td></tr>
  </table>
</td></tr>
</table>
</body></html>"""

    def create_prescription(self, patient):
        self.prescription_text.clear()
        doc = QTextDocument()
        doc.setDocumentMargin(0)
        doc.setPageSize(QSizeF(794, 1123))
        cursor = QTextCursor(doc)
        cursor.insertHtml(self._build_preview_html(patient))
        self.prescription_text.setDocument(doc)

    def _save_reportlab_pdf(self, path, patient):
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.lib.enums import TA_CENTER, TA_LEFT
        from reportlab.platypus import Paragraph, Table, TableStyle, Spacer, HRFlowable
        from reportlab.pdfgen import canvas
        from reportlab.lib.utils import ImageReader
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        pdfmetrics.registerFont(TTFont('SweetlyBroken', 'assets/Sweetly Broken SemiBold.ttf'))

        PW, PH = A4  # 595 x 842 points

        BLUE  = colors.HexColor("#1a5276")
        RED   = colors.HexColor("#c0392b")
        CREAM = colors.HexColor("#fefae0")

        visit_date = patient[6] if patient[6] else datetime.now().strftime("%d/%m/%Y")
        medicines  = patient[5].splitlines()

        # ── Fixed zone heights (points) ──────────────────────────────────────
        BANNER_H   = 22
        HEADER_H   = 95
        DIVIDER_H  = 4
        SIG_H      = 36
        RED_H      = 20
        BLUE_H     = 28
        FOOTER_H   = SIG_H + RED_H + BLUE_H        # 84
        BODY_H     = PH - BANNER_H - HEADER_H - DIVIDER_H - FOOTER_H  # fills remaining

        LEFT_W  = PW * 0.38
        RIGHT_W = PW * 0.62

        c = canvas.Canvas(path, pagesize=A4)

        # reportlab Y starts from BOTTOM — helper to convert from top
        def y(top_y):
            return PH - top_y

        cur_y = 0  # tracks current Y from TOP

        # ── 1. Outer border ───────────────────────────────────────────────────
        c.setStrokeColor(BLUE)
        c.setLineWidth(2)
        c.rect(0, 0, PW, PH, stroke=1, fill=0)

        # ── 2. Top banner ─────────────────────────────────────────────────────
        c.setFillColor(BLUE)
        c.rect(0, y(cur_y + BANNER_H), PW, BANNER_H, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Oblique", 10)
        c.drawCentredString(PW/2, y(cur_y + BANNER_H) + 7, "✦  Neuropsychiatry Clinic  ✦")
        cur_y += BANNER_H

        # ── 3. Header ─────────────────────────────────────────────────────────
        c.setFillColor(colors.white)
        c.rect(0, y(cur_y + HEADER_H), PW, HEADER_H, stroke=0, fill=1)

        # Logo
        logo_path = "assets/logo.png"
        if os.path.exists(logo_path):
            try:
                c.drawImage(logo_path, 12, y(cur_y + HEADER_H) + 10, width=70, height=70,
                            preserveAspectRatio=True, mask="auto")
            except Exception:
                pass

        # Doctor text (centered)
        cx = PW / 2
        ty = y(cur_y) - 10
        c.setFillColor(colors.grey)
        c.setFont("Helvetica-Oblique", 8)
        ty -= 16
        c.setFillColor(BLUE)
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(cx, ty, "Dr. Sher Ayub Dawar")
        ty -= 13
        c.setFillColor(colors.HexColor("#333333"))
        c.setFont("Helvetica", 7.5)
        for line in [
            "MBBS (KMC), MCPS (PSYCH), FCPS (PSYCH), CHPE",
            "Certified in Child & Adolescent Mental Health (KEMU)",
            "Certified in Cognitive Behaviour Therapy (KMU)",
            "Certified in Electroencephalography (ILAE)",
        ]:
            c.drawCentredString(cx, ty, line)
            ty -= 10
        c.setFillColor(RED)
        c.setFont("Helvetica-Bold", 8.5)
        c.drawCentredString(cx, ty, "CONSULTANT PSYCHIATRIST  |  PSYCHOTHERAPIST")
        ty -= 10
        c.setFillColor(colors.HexColor("#555555"))
        c.setFont("Helvetica", 7.5)
        c.drawCentredString(cx, ty, "Incharge Psychiatry Unit KGN Hospital Bannu")
        cur_y += HEADER_H

        # ── 4. Blue divider ───────────────────────────────────────────────────
        c.setFillColor(BLUE)
        c.rect(0, y(cur_y + DIVIDER_H), PW, DIVIDER_H, stroke=0, fill=1)
        cur_y += DIVIDER_H

        # ── 5. Body panels ────────────────────────────────────────────────────
        body_top_y = cur_y  # remember body start

        # Left panel background
        c.setFillColor(CREAM)
        c.rect(0, y(body_top_y + BODY_H), LEFT_W, BODY_H, stroke=0, fill=1)

        # Right panel background
        c.setFillColor(colors.white)
        c.rect(LEFT_W, y(body_top_y + BODY_H), RIGHT_W, BODY_H, stroke=0, fill=1)

        # Vertical divider between panels
        c.setStrokeColor(BLUE)
        c.setLineWidth(1.5)
        c.line(LEFT_W, y(body_top_y), LEFT_W, y(body_top_y + BODY_H))

        # ── Left panel content ────────────────────────────────────────────────
        pad = 12
        lx  = pad
        ly  = y(body_top_y) - pad  # start Y for left text

        def draw_field(label, value, ypos):
            c.setFillColor(colors.HexColor("#555555"))
            c.setFont("Helvetica-Bold", 9)
            c.drawString(lx, ypos, label)
            c.setFillColor(colors.black)
            c.setFont("Helvetica", 9)
            c.drawString(lx + 38, ypos, str(value))
            # Underline
            c.setStrokeColor(colors.HexColor("#aaaaaa"))
            c.setLineWidth(0.5)
            c.line(lx + 36, ypos - 2, LEFT_W - pad, ypos - 2)
            return ypos - 18

        ly = draw_field("ID:",   patient[0], ly)
        ly = draw_field("Name:", patient[1], ly)
        ly = draw_field("Age:",  patient[2], ly)
        ly = draw_field("Date:", visit_date, ly)

        ly -= 6
        c.setStrokeColor(colors.HexColor("#cccccc"))
        c.setLineWidth(0.5)
        c.line(lx, ly, LEFT_W - pad, ly)
        ly -= 10

        c.setFillColor(colors.HexColor("#333333"))
        c.setFont("Helvetica-Bold", 9)
        c.drawString(lx, ly, "Diagnosis:")
        ly -= 14
        c.setFillColor(colors.black)
        c.setFont("Helvetica", 9)
        for line in patient[4].splitlines():
            c.drawString(lx, ly, line.strip())
            ly -= 13

        # ── Right panel content ───────────────────────────────────────────────
        rx_x = LEFT_W + pad
        rx_y = y(body_top_y) - pad

        # Big Rx symbol
        c.setFillColor(RED)
        c.setFont("Times-Bold", 26)
        c.drawString(rx_x, rx_y - 20, "Rx")

        # Red line under Rx
        rx_y -= 24
        c.setStrokeColor(RED)
        c.setLineWidth(1.5)
        c.line(rx_x, rx_y, PW - pad, rx_y)
        rx_y -= 34

        # Medicines
        c.setFillColor(colors.black)
        c.setFont("SweetlyBroken", 36)
        c.setStrokeColor(colors.black)
        for med in medicines:
            if med.strip():
                c.drawString(rx_x, rx_y, med.strip())
                rx_y -= 40

        cur_y += BODY_H

        # ── 6. Signature area ─────────────────────────────────────────────────
        sig_top = y(cur_y)
        sig_line_x1 = PW * 0.62
        sig_line_x2 = PW - 20
        sig_line_y  = sig_top - SIG_H * 0.55

        c.setStrokeColor(colors.HexColor("#333333"))
        c.setLineWidth(0.8)
        c.line(sig_line_x1, sig_line_y, sig_line_x2, sig_line_y)
        c.setFillColor(colors.HexColor("#555555"))
        c.setFont("Helvetica", 7)
        c.drawCentredString((sig_line_x1 + sig_line_x2) / 2, sig_line_y - 9, "Signature")
        cur_y += SIG_H

        # ── 7. Red strip ──────────────────────────────────────────────────────
        c.setFillColor(RED)
        c.rect(0, y(cur_y + RED_H), PW, RED_H, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 8)
        c.drawCentredString(PW/2, y(cur_y + RED_H) + 6, "Not Valid For Medical Legal Use")
        cur_y += RED_H

        # ── 8. Blue footer ────────────────────────────────────────────────────
        c.setFillColor(BLUE)
        c.rect(0, y(cur_y + BLUE_H), PW, BLUE_H, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica", 7)
        c.drawCentredString(PW/2, y(cur_y + BLUE_H) + 14,
                            "Address: Bulbul Medical Center, Link Road Chowk, Township Hangu")
        c.drawCentredString(PW/2, y(cur_y + BLUE_H) + 4,
                            "Contact: 0335-9695946  |  0331-3033330")

        c.save()

    def print_prescription(self):
        if self.prescription_text.document().isEmpty():
            QMessageBox.warning(self, "Error", "No prescription loaded")
            return
        from PyQt6.QtGui import QPageSize, QPageLayout
        from PyQt6.QtCore import QMarginsF
        printer = QPrinter(QPrinter.PrinterMode.HighResolution)
        printer.setPageLayout(QPageLayout(
            QPageSize(QPageSize.PageSizeId.A4),
            QPageLayout.Orientation.Portrait,
            QMarginsF(0, 0, 0, 0)
        ))
        dialog = QPrintDialog(printer, self)
        if dialog.exec():
            self.prescription_text.print(printer)

    def save_pdf(self):
        if not self.current_patient:
            QMessageBox.warning(self, "Error", "No prescription loaded")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Save PDF", "", "PDF Files (*.pdf)")
        if not path:
            return
        if not path.lower().endswith(".pdf"):
            path += ".pdf"
        try:
            self._save_reportlab_pdf(path, self.current_patient)
            QMessageBox.information(self, "Success", f"Prescription saved to {path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save PDF:\n{e}")