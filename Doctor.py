from PyQt5.QtWidgets import (
    QWidget,QLabel,QComboBox, QVBoxLayout, QHBoxLayout,
    QScrollArea, QListWidget, QMainWindow, QToolBar, QAction, QGroupBox, QLineEdit, QDateEdit,
    QTableWidget, QTextEdit, QTableWidgetItem, QHeaderView, QAbstractItemView, QMenu, QGridLayout
)
from PyQt5.QtGui import QPixmap
from PyQt5.QtPrintSupport import QPrintDialog, QPrinter
from PyQt5.QtCore import Qt, QDate, pyqtSignal
from Structuring import *
from datetime import datetime

############################################################################################################################################################################################################################################################################################################

class PatientCard(QFrame):
    # Custom signal to notify the main window when a status changes
    statusChanged = pyqtSignal(str, str) # (patient_id, new_status)
    patientCalled = pyqtSignal(str, str) # (patient_id, name)

    def __init__(self, name, patient_id, status):
        super().__init__()
        self.name = name
        self.patient_id = patient_id
        self.status = status.lower()
        self.setFixedSize(360, 250)
        self.setCursor(Qt.PointingHandCursor)
        self.initUI()

    def initUI(self):
        self.layout = QVBoxLayout()
        
        colors = {
            "waiting": "#2ecc71",
            "in-treatment": "#e67e22",
            "discharged": "#e74c3c"
        }
        bg_color = colors.get(self.status, "#95a5a6")

        self.setStyleSheet(f"""
            QFrame {{
                background-color: {bg_color};
                border-radius: 15px;
                border: 3px solid white;
            }}
            QLabel {{
                color: black;
                background: transparent;
            }}
        """)

        icon_label = QLabel("👤")
        icon_label.setFont(QFont("Arial", 40))
        icon_label.setAlignment(Qt.AlignCenter)

        self.name_label = QLabel(self.name)
        self.name_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.name_label.setAlignment(Qt.AlignCenter)

        id_label = QLabel(f"ID: {self.patient_id}")
        id_label.setFont(QFont("Segoe UI", 11))
        id_label.setAlignment(Qt.AlignCenter)

        self.status_label = QLabel(self.status.upper())
        self.status_label.setFont(QFont("Segoe UI", 10, QFont.Bold))
        self.status_label.setStyleSheet("background-color: white; border-radius: 5px; padding: 2px;")
        self.status_label.setAlignment(Qt.AlignCenter)

        self.layout.addWidget(icon_label)
        self.layout.addWidget(self.name_label)
        self.layout.addWidget(id_label)
        self.layout.addStretch()
        self.layout.addWidget(self.status_label)
        self.setLayout(self.layout)

    def mousePressEvent(self, event):
        """Right-click or Left-click opens the interaction menu."""
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background-color: white; 
                color: black; 
                font-size: 25px; 
                font-weight: bold;
                border: 2px solid #2c3e50;
                padding: 5px;
            }
            QMenu::item {
                padding: 10px 25px 10px 25px;
                background-color: transparent;
            }
            QMenu::item:selected {
                background-color: #3498db; /* Light blue hover background */
                color: white;              /* White text on hover */
                border-radius: 5px;
            }
        """)
      
       
        
        # Action 1: Calling (Only if waiting)
        if self.status == "waiting":
            call_action = menu.addAction("🔔 Call Patient to Office")
            call_action.triggered.connect(lambda: self.patientCalled.emit(self.patient_id, self.name))
            menu.addSeparator()

        # Action 2: Switch Status
        to_waiting = menu.addAction("Set to: WAITING")
        to_treatment = menu.addAction("Set to: IN-TREATMENT")
        to_discharged = menu.addAction("Set to: DISCHARGED")

        # Connect actions
        to_waiting.triggered.connect(lambda: self.statusChanged.emit(self.patient_id, "waiting"))
        to_treatment.triggered.connect(lambda: self.statusChanged.emit(self.patient_id, "in-treatment"))
        to_discharged.triggered.connect(lambda: self.statusChanged.emit(self.patient_id, "discharged"))

        menu.exec_(event.globalPos())

class Patients_Queue_Vision(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Patient View Queue")
        self.setStyleSheet("background-color: white;")
        self.setGeometry(450,150,2000,1000)
        self.setFixedSize(2000,1000)
        
        # Store patient data in a dictionary for easy updates
        self.patient_data = [
            ["John Doe", "001", "discharged"],
            ["Jane Smith", "002", "discharged"],
            ["Alice Brown", "003", "discharged"],
            ["Bob Wilson", "004", "discharged"],
            ["Charlie Day", "005", "in-treatment"],
            ["Diana Prince", "006", "waiting"],
            ["Edward Norton", "007", "waiting"],
            ["Abderrahmen Benabbas", "008", "waiting"],
            ["Debouze Adnane", "009", "waiting"],
            ["Abderrahmen Boulaksaa", "010", "waiting"],
            ["Selaoui Oussama", "011", "waiting"],
            ["Abdelli Amine", "012", "waiting"],
            ["Achouri Aissa", "013", "waiting"],
            ["Sabegh Islam", "014", "waiting"],
            ["Lamouri Yakoub", "015", "waiting"],
            ["Bouzid Amdjed", "016", "waiting"],
            ["Adem Kolli", "017", "waiting"]
        ]
        self.initUI()

    def initUI(self):
        self.main_layout = QVBoxLayout(self)
        
        
        
        header_text = QLabel("👨👩 Available Patients")
        header_text.setFont(QFont("Segoe UI", 25, QFont.Bold))
        header_text.setStyleSheet("color: black; margin-bottom: 10px; border: 5px solid black; border-radius: 15px; padding: 10px")
        header_text.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(header_text)
        
        
      

        # Scroll Area
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("border: none; background-color: transparent;")
        
        self.refresh_grid()
        self.main_layout.addWidget(self.scroll)

    def refresh_grid(self):
        """Clears and rebuilds the grid based on current patient_data."""
        container = QWidget()
        grid = QGridLayout(container)
        grid.setSpacing(25)
        
        cols = 5
        for index, (name, pid, status) in enumerate(self.patient_data):
            card = PatientCard(name, pid, status)
            card.statusChanged.connect(self.update_patient_status)
            card.patientCalled.connect(self.call_patient_animation)
            grid.addWidget(card, index // cols, index % cols)

        self.scroll.setWidget(container)

    def update_patient_status(self, pid, new_status):
        """Updates the internal data and refreshes UI."""
        for p in self.patient_data:
            if p[1] == pid:
                p[2] = new_status
                break
        self.refresh_grid()

    def call_patient_animation(self, pid, name):
        """Logic for calling a patient."""
        QMessageBox.information(self, "Calling Patient", f"Paging {name} (ID: {pid}) to the doctor's office...")
        # In a real app, this would send a signal to the waiting room monitor

############################################################################################################################################################################################################################################################################################################

class My_Patients(QScrollArea):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 2300, 1250)
        self.setFixedSize(2300,1250)
        self.setStyleSheet("QScrollArea { border: none; background: #F8FAFC; }")

        self.child_windows = []  # Keep references to prevent garbage collection

        container = QWidget()
        container.setStyleSheet("background: white;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(90)

        # Header
        layout.addWidget(SectionTitle("👨👩 Patients"))

        Emergency_label = QLabel("👨👩 View Available Patients")
        Emergency_label.setStyleSheet("color: black; font-size: 40px; font-weight: bold; border: 5px solid black; border-radius: 25px; padding: 20px;")
        layout.addWidget(Emergency_label)

        # Action buttons
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(12)
        btn_row_1.addWidget(ActionButton("👨👩 View Patients", "#0369A1"))
        btn_row_1.addWidget(ActionButton("🚹🚺 View Queue",  "#E21223", on_click=self.open_patient_queue))
        btn_row_1.addStretch()
        layout.addLayout(btn_row_1)


        layout.addStretch()
        self.setWidget(container)
        self.show()

    def open_patient_queue(self):
        window = Patients_Queue_Vision()
        self.child_windows.append(window)
        window.show()   



############################################################################################################################################################################################################################################################################################################

class AI_Assistant(QScrollArea):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 2300, 1250)
        self.setFixedSize(2300,1250)
        self.setStyleSheet("QScrollArea { border: none; background: #F8FAFC; }")

        self.child_windows = []  # Keep references to prevent garbage collection

        container = QWidget()
        container.setStyleSheet("background: white;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(90)

        # Header
        layout.addWidget(SectionTitle("🤖🔍 AI Assistant"))

        Emergency_label = QLabel("🤖🔍 AI Helper Services")
        Emergency_label.setStyleSheet("color: black; font-size: 40px; font-weight: bold; border: 5px solid black; border-radius: 25px; padding: 20px;")
        layout.addWidget(Emergency_label)

        # Action buttons
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(12)
        btn_row_1.addWidget(ActionButton("🤖🔍 Check Disease", "#16A34A"))
        btn_row_1.addWidget(ActionButton("🤖🔍 Check Risk Level",  "#E3F307"))
        btn_row_1.addWidget(ActionButton("🤖📋 View History",  "#E21223"))
        btn_row_1.addStretch()
        layout.addLayout(btn_row_1)


        layout.addStretch()
        self.setWidget(container)
        self.show()

############################################################################################################################################################################################################################################################################################################

class HistoryDialog(QDialog):
    """Simple dialog to show and load previous prescriptions."""
    def __init__(self, parent, history_list):
        super().__init__(parent)
        self.history = history_list
        self.setWindowTitle("Previous Prescriptions - Doctor's History")
        self.resize(600, 400)

        layout = QVBoxLayout(self)

        self.list_widget = QListWidget()
        for idx, pres in enumerate(history_list):
            patient = pres.get("patient_name", "Unknown")
            date = pres.get("date", "N/A")
            meds_count = len(pres.get("medicines", []))
            self.list_widget.addItem(f"#{idx+1} • {patient} • {date} • {meds_count} medication(s)")
        layout.addWidget(self.list_widget)

        btn_layout = QHBoxLayout()
        load_btn = QPushButton("Load Selected Prescription")
        load_btn.clicked.connect(self.load_selected)
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.reject)

        btn_layout.addWidget(load_btn)
        btn_layout.addWidget(close_btn)
        layout.addLayout(btn_layout)

    def load_selected(self):
        row = self.list_widget.currentRow()
        if row >= 0:
            self.parent().load_prescription(self.history[row])
            self.accept()


class PrescriptionWidget(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Medical Prescription Creator")
        self.setStyleSheet("background-color:white;")
        self.setGeometry(600, 150, 1700, 1100)
        self.setFixedSize(1700,1100)
        

        # In-memory storage for previous prescriptions (ready for database)
        self.prescription_history = []

        # Main layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QHBoxLayout(self.central_widget)

        self.left_layout = QVBoxLayout()

        # ==================== TOOLBAR ====================
        self.toolbar = QToolBar("Main Toolbar")
        self.toolbar.setStyleSheet("""
            /* Remove the colon after QToolBar and QToolButton */
            QToolBar { spacing: 20px;padding: 10px; }  
    
            QToolButton { 
                background-color: #2ecc71; 
                color: white; 
                padding: 10px; 
                border-radius: 8px; 
                font-weight: bold; 
                font-size: 20px; 
            }                                  
    
           QToolButton:hover { background-color: lightblue; }
           QToolButton:pressed { background-color: darkblue; }
        """)

        self.addToolBar(self.toolbar)

        print_action = QAction("🖨️ Print Prescription", self)
        print_action.triggered.connect(self.print_document)
        self.toolbar.addAction(print_action)

        save_action = QAction("💾 Save Prescription", self)
        save_action.triggered.connect(self.save_prescription)
        self.toolbar.addAction(save_action)


        # ==================== PATIENT INFORMATION ====================
        patient_group = QGroupBox("Patient Information")
        patient_group.setStyleSheet("QGroupBox { font-size: 25px; font-weight: bold; margin-top: 10px; border:3px solid black; border-radius: 10px; padding:20px;}")
        patient_form = QFormLayout(patient_group)

        self.patient_name = QLineEdit()
        self.patient_name.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.patient_name.setPlaceholderText("Full name of patient")

        self.date_edit = QDateEdit()
        self.date_edit.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)

        self.age_edit = QLineEdit()
        self.age_edit.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.age_edit.setPlaceholderText("Age")

        self.sex_combo = QComboBox()
        self.sex_combo.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.sex_combo.addItems(["Male", "Female", "Other"])

        self.patient_name_label = QLabel("Patient Name")
        self.patient_name_label.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.date_label = QLabel("Date")
        self.date_label.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.age_label = QLabel("Age")
        self.age_label.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.sex_label = QLabel("Sex")
        self.sex_label.setStyleSheet("color:black;font-weight:bold;font-size:25px;")

        patient_form.addRow(self.patient_name_label, self.patient_name)
        patient_form.addRow(self.date_label, self.date_edit)
        patient_form.addRow(self.age_label, self.age_edit)
        patient_form.addRow(self.sex_label, self.sex_combo)

        self.left_layout.addWidget(patient_group)

        # ==================== MEDICATIONS TABLE ====================
        med_group = QGroupBox("Medications (add as many as needed)")
        med_group.setStyleSheet("QGroupBox { font-size: 25px; font-weight: bold; margin-top: 10px; border:3px solid black; border-radius: 10px; padding:20px;}")
        med_layout = QVBoxLayout(med_group)

        self.medicines_table = QTableWidget(0, 4)
        self.medicines_table.setStyleSheet("font-size:15px;font-weight:bold;")
        self.medicines_table.setHorizontalHeaderLabels([
            "Medication Name", "Dosage", "Frequency", "Duration"
        ])
        self.medicines_table.horizontalHeader().setStretchLastSection(True)
        self.medicines_table.setMinimumHeight(220)
        med_layout.addWidget(self.medicines_table)

        btn_layout = QHBoxLayout()
        add_btn = QPushButton("➕ Add Medication")
        add_btn.setStyleSheet(f"""
            QPushButton {{
                background: #47BA47;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 25px;
                font-weight: bold;
                padding: 10 20px;
            }}
            QPushButton:hover {{ opacity: 0.85; background: #13FF00CC;}}
        """)
        add_btn.clicked.connect(self.add_medication_row)
        del_btn = QPushButton("🗑️ Delete Selected")
        del_btn.setStyleSheet(f"""
            QPushButton {{
                background: #F20A0A ;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 25px;
                font-weight: bold;
                padding: 10 20px;
            }}
            QPushButton:hover {{ opacity: 0.85; background: #FF0000CC;}}
        """)
        del_btn.clicked.connect(self.delete_selected_medication)

        btn_layout.addWidget(add_btn)
        btn_layout.addWidget(del_btn)
        med_layout.addLayout(btn_layout)

        self.left_layout.addWidget(med_group)

        # ==================== PREVIEW ====================
        preview_label = QLabel("📄 Live Prescription Preview (what will be printed)")
        preview_label.setStyleSheet("font-size: 25px; font-weight: bold; margin-top: 10px;")

        self.right_layout = QVBoxLayout()
        self.right_layout.addWidget(preview_label)

        self.editor = QTextEdit()
        self.editor.setReadOnly(True)
        self.editor.setStyleSheet("""
            QTextEdit {
                background-color: white;
                border: 2px solid #2c3e50;
                padding: 50px;
                line-height: 1.6;
            }
        """)
        self.editor.setFont(QFont("Times New Roman", 12))
        self.right_layout.addWidget(self.editor)

        self.main_layout.addLayout(self.left_layout)
        self.main_layout.addLayout(self.right_layout)

        # Initial preview
        self.update_preview()

        # Connect live updates
        self.patient_name.textChanged.connect(self.update_preview)
        self.age_edit.textChanged.connect(self.update_preview)
        self.sex_combo.currentIndexChanged.connect(self.update_preview)
        self.date_edit.dateChanged.connect(self.update_preview)
        self.medicines_table.cellChanged.connect(self.update_preview)

    def add_medication_row(self):
        """Add a new empty row to the medications table."""
        row = self.medicines_table.rowCount()
        self.medicines_table.insertRow(row)
        # Optional: pre-fill example values
        if row == 0:
            self.medicines_table.setItem(row, 0, QTableWidgetItem("Amoxicillin"))
            self.medicines_table.setItem(row, 1, QTableWidgetItem("500mg"))
            self.medicines_table.setItem(row, 2, QTableWidgetItem("3 times daily"))
            self.medicines_table.setItem(row, 3, QTableWidgetItem("7 days"))

    def delete_selected_medication(self):
        """Remove the currently selected medication row."""
        current_row = self.medicines_table.currentRow()
        if current_row >= 0:
            self.medicines_table.removeRow(current_row)

    def get_current_data(self):
        """Return the complete prescription as a dictionary (ready for DB)."""
        # Collect medications
        medicines = []
        for row in range(self.medicines_table.rowCount()):
            name_item = self.medicines_table.item(row, 0)
            if name_item and name_item.text().strip():
                medicines.append({
                    "name": name_item.text().strip(),
                    "dosage": (self.medicines_table.item(row, 1) or QTableWidgetItem("")).text().strip(),
                    "frequency": (self.medicines_table.item(row, 2) or QTableWidgetItem("")).text().strip(),
                    "duration": (self.medicines_table.item(row, 3) or QTableWidgetItem("")).text().strip(),
                })

        data = {
            "doctor_name": "Dr. John Doe, M.D.",
            "license": "License #123456",
            "address": "123 Medical Center Way, Health City",
            "tel": "(555) 010-9988",
            "patient_name": self.patient_name.text().strip() or "Unknown Patient",
            "date": self.date_edit.date().toString("yyyy-MM-dd"),
            "age": self.age_edit.text().strip() or "N/A",
            "sex": self.sex_combo.currentText(),
            "medicines": medicines,
            "saved_at": datetime.now().isoformat(),
            # TODO: Add doctor_id / patient_id when connecting to real database
        }
        return data

    def generate_html(self, data):
        """Build beautiful HTML from the dictionary (same style as original)."""
        # Build medications list
        meds_html = ""
        if data["medicines"]:
            for med in data["medicines"]:
                meds_html += f"""
                <p style="margin: 8px 0;">
                    <strong>{med['name']}</strong> — 
                    {med['dosage']}__________{med['frequency']}__________{med['duration']}
                </p>"""
        else:
            meds_html = '<p style="color: #bdc3c7; font-style: bold;">[No medications added yet...]</p>'

        template = f"""
        <div style="text-align: center;">
            <h1 style="margin: 0; color: #2c3e50;">{data['doctor_name']}</h1>
            <p style="margin: 0;">{data['license']}</p>
            <p style="margin: 0;">{data['address']}</p>
            <p>Tel: {data['tel']}</p>
            <hr style="border: 1px solid #2c3e50;">
        </div>
        <br>
        <div style="margin-top: 20px;">
            <p><strong>Patient Name:</strong> {data['patient_name']} &nbsp;&nbsp;&nbsp; 
               <strong>Date:</strong> {data['date']}</p>
            <p><strong>Age/Sex:</strong> {data['age']} / {data['sex']}</p>
        </div>
        <br>
        <div style="min-height: 420px; border: 1px dashed #95a5a6; padding: 20px;">
            <h3 style="margin-top:0; color:#2c3e50;">Rx</h3>
            {meds_html}
        </div>
        <br><br><br>
        <div style="text-align: right; margin-top: 50px;">
            <p>__________________________</p>
            <p><strong>Doctor's Signature</strong></p>
        </div>
        """
        return template

    def update_preview(self):
        """Regenerate the preview HTML from current form data."""
        data = self.get_current_data()
        html = self.generate_html(data)
        self.editor.setHtml(html)

    def save_prescription(self):
        """Save the current prescription as a dictionary (for your database)."""
        if not self.patient_name.text().strip():
            QMessageBox.warning(self, "Missing Info", "Please enter patient name before saving.")
            return

        data = self.get_current_data()

        # Store in memory (this is where you will connect to your real database)
        self.prescription_history.append(data)


        QMessageBox.information(
            self,
            "✅ Saved Successfully",
            f"Prescription for <b>{data['patient_name']}</b> saved!\n\n"
            f"• {len(data['medicines'])} medication(s)\n"
            f"• Ready for database storage (dict structure above)\n\n"
            "Check console for the full dictionary."
        )
        print("📦 SAVED PRESCRIPTION DICTIONARY:\n", data)  # For you to see the structure

    def load_prescription(self, data):
        """Load a previous prescription back into the form."""
        self.patient_name.setText(data.get("patient_name", ""))
        self.date_edit.setDate(QDate.fromString(data.get("date", ""), "yyyy-MM-dd"))
        self.age_edit.setText(data.get("age", ""))
        self.sex_combo.setCurrentText(data.get("sex", "Male"))

        # Clear and refill medications table
        self.medicines_table.setRowCount(0)
        for med in data.get("medicines", []):
            row = self.medicines_table.rowCount()
            self.medicines_table.insertRow(row)
            self.medicines_table.setItem(row, 0, QTableWidgetItem(med.get("name", "")))
            self.medicines_table.setItem(row, 1, QTableWidgetItem(med.get("dosage", "")))
            self.medicines_table.setItem(row, 2, QTableWidgetItem(med.get("frequency", "")))
            self.medicines_table.setItem(row, 3, QTableWidgetItem(med.get("duration", "")))

        self.update_preview()
        QMessageBox.information(self, "Loaded", f"Prescription for {data.get('patient_name')} loaded successfully.")

    def view_history(self):
        """Show all previous prescriptions saved by this doctor."""
        if not self.prescription_history:
            QMessageBox.information(self, "History", "No previous prescriptions saved yet.\n\nSave a few to see them here.")
            return
        dialog = HistoryDialog(self, self.prescription_history)
        dialog.exec_()

    def print_document(self):
        """Print the current preview (same as original)."""
        printer = QPrinter(QPrinter.HighResolution)
        dialog = QPrintDialog(printer, self)
        if dialog.exec_() == QPrintDialog.Accepted:
            self.editor.print_(printer) 


class PerscriptionDetailDialog(QDialog):
    def __init__(self, user_data, parent=None):
        super().__init__(parent)
        self.user_data = user_data
    
        self.setWindowTitle("Prescription Details")
        self.setFixedSize(950, 800) 
        self.setStyleSheet("background-color: white;")
        
        self.main_layout = QVBoxLayout()

        # Form section for Patient Info
        self.form_group = QGroupBox("Patient Information")
        self.form_group.setStyleSheet("font-weight: bold; font-size: 18px; color: #2c3e50;")
        form = QFormLayout()
        form.setSpacing(10)
        self.inputs = {}
        
        # Display basic info, skip the Medicines list for now
        for key, value in self.user_data.items():
            if key == "Medicines":
                continue
                
            label = QLabel(str(key))
            label.setStyleSheet("color:black; font-weight:bold; font-size:18px;")
            
            line_edit = QLineEdit(str(value))
            line_edit.setStyleSheet("""
                background-color: #f2f2f2; color: #555; padding: 6px; 
                border-radius: 5px; font-size: 18px; border: 1px solid #ccc;
            """)
            line_edit.setReadOnly(True) 
            form.addRow(label, line_edit)
            self.inputs[key] = line_edit

        self.form_group.setLayout(form)
        self.main_layout.addWidget(self.form_group)

        # --- Medicines Table Section ---
        self.med_label = QLabel("Prescribed Medicines")
        self.med_label.setStyleSheet("font-weight: bold; font-size: 20px; color: #2980b9; margin-top: 10px;")
        self.main_layout.addWidget(self.med_label)

        self.med_table = QTableWidget()
        self.med_table.setColumnCount(4)
        self.med_table.setHorizontalHeaderLabels(["Medicine", "Dosage", "Frequency", "Duration"])
        self.med_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.med_table.setStyleSheet("font-size: 16px; border: 1px solid #dfe6e9;")
        self.med_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        
        self.load_medicines()
        self.main_layout.addWidget(self.med_table)

        # Buttons
        self.btn_layout = QHBoxLayout() # Changed to horizontal for better look
        self.btn_edit = QPushButton("Edit Info")
        self.btn_save = QPushButton("Save Changes")
        self.btn_delete = QPushButton("Delete Record")
        
        # Styling
        btn_style = "QPushButton { color: white; padding: 12px; border-radius: 8px; font-weight: bold; font-size:18px; }"
        self.btn_edit.setStyleSheet(btn_style + "QPushButton { background-color: #3498db; }")
        self.btn_save.setStyleSheet(btn_style + "QPushButton { background-color: #2ecc71; }")
        self.btn_delete.setStyleSheet(btn_style + "QPushButton { background-color: #e74c3c; }")

        self.btn_save.setVisible(False) 
        self.btn_delete.clicked.connect(self.confirm_delete)
        self.btn_edit.clicked.connect(self.enable_editing)
        self.btn_save.clicked.connect(self.save_changes)

        self.btn_layout.addWidget(self.btn_edit)
        self.btn_layout.addWidget(self.btn_save)
        self.btn_layout.addWidget(self.btn_delete)

        self.main_layout.addLayout(self.btn_layout)
        self.setLayout(self.main_layout)

    def load_medicines(self):
        medicines = self.user_data.get("Medicines", [])
        self.med_table.setRowCount(len(medicines))
        for row, med in enumerate(medicines):
            self.med_table.setItem(row, 0, QTableWidgetItem(med.get('name', '')))
            self.med_table.setItem(row, 1, QTableWidgetItem(med.get('dosage', '')))
            self.med_table.setItem(row, 2, QTableWidgetItem(med.get('frequency', '')))
            self.med_table.setItem(row, 3, QTableWidgetItem(med.get('duration', '')))

    def enable_editing(self):
        for key, field in self.inputs.items():
            field.setReadOnly(False)
            field.setStyleSheet("background-color: white; color: black; padding: 6px; border: 2px solid #3498db; font-size: 18px;")
        
        # Allow editing the medicine table too
        self.med_table.setEditTriggers(QAbstractItemView.DoubleClicked)
        self.med_table.setStyleSheet("font-size: 16px; border: 2px solid #3498db;")
        
        self.btn_edit.setVisible(False)
        self.btn_save.setVisible(True)

    def save_changes(self):
        # Update basic info
        for key, widget in self.inputs.items():
            self.user_data[key] = widget.text()
        
        # Update medicines from table
        updated_meds = []
        for row in range(self.med_table.rowCount()):
            updated_meds.append({
                'name': self.med_table.item(row, 0).text(),
                'dosage': self.med_table.item(row, 1).text(),
                'frequency': self.med_table.item(row, 2).text(),
                'duration': self.med_table.item(row, 3).text()
            })
        self.user_data["Medicines"] = updated_meds
        
        QMessageBox.information(self, "Success", "Prescription updated successfully!")
        self.done(1)

    def confirm_delete(self):
        reply = QMessageBox.question(self, 'Confirm Deletion', "Delete this record permanently?", QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.done(8)


class Perscription_View_Search_Delete(QWidget):
    def __init__(self):
        super().__init__()
        self.data = [
            {"FirstName": "Debouze", "LastName": "Adnane", "Birth Date":"05/11/2004", "Gender":"Male", "Age": "22", "Date":"2026-04-22T15:48:52.538243", "Medicines":[{'name': 'Amoxicillin', 'dosage': '500mg', 'frequency': '3 times daily', 'duration': '7 days'}, {'name': 'doliparene', 'dosage': '1000mg', 'frequency': '7 times daily', 'duration': '7 days'}]},
            {"FirstName": "Benabbas", "LastName": "Abderrahmen", "Birth Date":"03/12/2001", "Gender":"Male", "Age":"25", "Date":"2026-04-22T15:55:52.538243", "Medicines":[{'name': 'Amoxicillin', 'dosage': '500mg', 'frequency': '3 times daily', 'duration': '7 days'}, {'name': 'doliparene', 'dosage': '1000mg', 'frequency': '7 times daily', 'duration': '7 days'}]},
        ]
        
        self.setWindowTitle("View/Search/Update for Prescription")
        self.setStyleSheet("background-color:white")
        self.setFixedSize(1700, 800)
        self.main_layout = QVBoxLayout()

        self.title = QLabel("🗃️🔍 Prescription General View 🔍")
        self.title.setStyleSheet("font-size: 40px; font-weight: bold; margin: 10px;")
        self.title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(self.title)

        # Search Section
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setStyleSheet("padding:8px; border-radius:10px; font-weight:bold; font-size:25px; border:4px solid black;")
        self.search_input.setPlaceholderText("Search for Patient...")  # Fix 0: was "Doctor"
        self.search_input.textChanged.connect(self.filter_table)

        self.search_label = QLabel("Search 🔍:")
        self.search_label.setStyleSheet("font-weight:bold; font-size:30px;")
        search_layout.addWidget(self.search_label)
        search_layout.addWidget(self.search_input)
        self.main_layout.addLayout(search_layout)

        # Table Section
        self.table = QTableWidget()
        self.table.setStyleSheet("font-size:25px;font-weight:bold;")
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Full Name", "Birth Date", "Age", "Date"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        
        self.table.doubleClicked.connect(self.open_detail)
        
        self.main_layout.addWidget(self.table)
        self.setLayout(self.main_layout)
        self.load_table_data(self.data)

    def load_table_data(self, dataset):
        self.table.setRowCount(len(dataset))
        for row, user in enumerate(dataset):
            self.table.setItem(row, 0, QTableWidgetItem(f"{user['FirstName']} {user['LastName']}"))
            self.table.setItem(row, 1, QTableWidgetItem(user["Birth Date"]))
            self.table.setItem(row, 2, QTableWidgetItem(user["Age"]))
            self.table.setItem(row, 3, QTableWidgetItem(user["Date"]))

    def filter_table(self):
        text = self.search_input.text().lower()
        # Fix 1: search by FirstName/LastName and Email instead of non-existent "Username"
        filtered = [
            u for u in self.data
            if text in u["FirstName"].lower()
            or text in u["LastName"].lower()
            or text in u["Birth Date"].lower()
            or text in u["Date"].lower()
        ]
        self.load_table_data(filtered)

    def open_detail(self):
        current_row = self.table.currentRow()
        if current_row < 0: return
        
        # Fix 2: reconstruct full name from the cell, then match by FirstName+LastName
        full_name = self.table.item(current_row, 0).text()
        user_info = next(
            (u for u in self.data if f"{u['FirstName']} {u['LastName']}" == full_name),
            None
        )
        
        if user_info is None: return  # Safety guard if no match found
        
        dialog = PerscriptionDetailDialog(user_info, self)
        result = dialog.exec_()
        
        if result == 8:  # Deletion
            self.data.remove(user_info)
        
        self.filter_table()                   

class Prescriptions(QScrollArea):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 2300, 1250)
        self.setFixedSize(2300,1250)
        self.setStyleSheet("QScrollArea { border: none; background: #F8FAFC; }")

        self.child_windows = []  # Keep references to prevent garbage collection

        container = QWidget()
        container.setStyleSheet("background: white;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(90)

        # Header
        layout.addWidget(SectionTitle("📄🖊️ Prescriptions"))

        doctor_label = QLabel("📄🖊️ Medical Prescription")
        doctor_label.setStyleSheet("color: black; font-size: 40px; font-weight: bold; border: 5px solid black; border-radius: 25px; padding: 20px;")
        layout.addWidget(doctor_label)

        # Action buttons
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(12)
        btn_row_1.addWidget(ActionButton("📄🖊️ Create Prescription",   "#0369A1", on_click=self.open_prescription_creator))
        btn_row_1.addWidget(ActionButton("📋🔍  View Update",   "#16A34A", on_click=self.open_prescription_view))
        btn_row_1.addStretch()
        layout.addLayout(btn_row_1)

        layout.addStretch()
        self.setWidget(container)
        self.show()

    def open_prescription_creator(self):
        window = PrescriptionWidget()
        self.child_windows.append(window)
        window.show()

    def open_prescription_view(self):
        window = Perscription_View_Search_Delete()
        self.child_windows.append(window) 
        window.show()    
        
class Doctor_Profile(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(2300,1250)
        self.setStyleSheet("background-color: #FFFFFF;")

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ── LEFT SIDEBAR ──────────────────────────────────────────────────────
        left_pane = QFrame()
        left_pane.setFixedWidth(600)
        left_pane.setStyleSheet("""
            QFrame {
                background-color: #59CCFF;
                border-top-left-radius: 0px;
                border-bottom-left-radius: 0px;
                border-top-right-radius: 20px;
                border-bottom-right-radius: 20px;
            }
        """)
        left_layout = QVBoxLayout(left_pane)
        left_layout.setAlignment(Qt.AlignCenter)
        left_layout.setSpacing(12)

        # Profile Image (Placeholder)
        profile_img = QLabel()
        # Note: Replace 'profile.png' with your actual image path
        pixmap = QPixmap('assets/doctor.png') 
        if pixmap.isNull():
            profile_img.setText("👤")
            profile_img.setStyleSheet("font-size: 80px; color: white;")
        else:
            profile_img.setPixmap(pixmap.scaled(500, 500, Qt.KeepAspectRatio, Qt.SmoothTransformation))


        left_layout.addStretch()
        left_layout.addWidget(profile_img, alignment=Qt.AlignCenter)
        left_layout.addStretch()    

        # Divider
        div = QFrame()
        div.setFrameShape(QFrame.HLine)
        div.setFixedWidth(130)
        div.setStyleSheet("background: rgba(255,255,255,0.35); max-height:1px; border:none;")


        left_layout.addStretch()
        left_layout.addSpacing(6)
        left_layout.addWidget(div, alignment=Qt.AlignCenter)
        left_layout.addSpacing(6)
        left_layout.addStretch()

        # ── RIGHT CONTENT ─────────────────────────────────────────────────────
        right_pane = QWidget()
        right_pane.setStyleSheet("background: #FFFFFF;")
        right_layout = QVBoxLayout(right_pane)
        right_layout.setContentsMargins(36, 36, 36, 36)
        right_layout.setSpacing(14)

        # Header
        title = QLabel("💻🪪 Profile Information")
        title.setStyleSheet("font-size: 50px; color: black; font-weight: bold;")

        subtitle = QLabel("Personal details and account info")
        subtitle.setStyleSheet("font-size: 12px; color: #94A3B8;")

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("background: black; max-height:5px; border:none;color:black")

        right_layout.addWidget(title)
        right_layout.addWidget(subtitle)
        right_layout.addWidget(line)
        right_layout.addSpacing(4)

        # Info rows
        for field, value in [
            ("First Name",  "Abderrahmen"),
            ("Last Name",   "Benabbas"),
            ("Birth Date",  "03/12/2001"),
            ("Gender",      "Male"),
            ("Role",        "Doctor"),
            ("Email",       "abenabasse@example.com"),
            ("Location",    "Guelma, Algeria"),
            ("Member Since","2023"),
        ]:
            label = QLabel(field + " : " + value)
            label.setStyleSheet("color:black; font-size: 30px;font-weight: bold;")
            right_layout.addWidget(label)

        right_layout.addStretch()

        # Assemble
        main_layout.addWidget(left_pane)
        main_layout.addWidget(right_pane)

        self.show()

############################################################################################################################################################################################################################################################################################################

class DoctorDashboard(QScrollArea):
    def __init__(self):
        super().__init__()
        #self.setGeometry(100, 100, 2300, 1250)
        self.setStyleSheet("background-color:white;")
        #self.setWidgetResizable(True)
        #self.setStyleSheet("QScrollArea { border: none; background: #F8FAFC; }")

        container = QWidget()
        container.setStyleSheet("background: #F8FAFC;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(24)

        layout.addWidget(SectionTitle("Doctor Dashboard"))
        sub = QLabel("Your patients & emergency cases")
        sub.setStyleSheet("color: #94A3B8; font-size: 13px;")
        layout.addWidget(sub)

        # Stat cards
        cards_row = QHBoxLayout()
        cards_row.setSpacing(16)
        for icon, title, value, color in [
            ("👨", "Total Patients",     "18",  "#0369A1"),
            ("🚨", "Critical Cases",   "3",   "#DC2626"),
            ("📅", "Appointments",     "7",   "#16A34A"),
            ("✅", "Discharged Today", "2",   "#D97706"),
        ]:
            cards_row.addWidget(StatCard(icon, title, value, color))
        cards_row.addStretch()
        
        # Refresh Button
        Ref_Btn = QPushButton("Refresh")
        Ref_Btn.setCursor(Qt.PointingHandCursor)
        Ref_Btn.setFixedSize(150, 150)
        Ref_Btn.setStyleSheet(f"""
            QPushButton {{
                background: red;
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 25px;
                font-weight: bold;
                padding: 0 20px;
            }}
            QPushButton:hover {{ opacity: 0.85; background: blue;}}
        """)

        # Central Picture
        central_picture = QLabel()
        central_picture.setFixedSize(900, 800)
        central_picture.setScaledContents(True)

        # --- FIX 1: Center the content (image/text) inside the label ---
        central_picture.setAlignment(Qt.AlignCenter)

        image_path = "assets/picture1.png"
        pixmap = QPixmap(image_path)

        if pixmap.isNull():
            # Fallback gradient if image is not found
            central_picture.setStyleSheet("""
                    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                    stop:0 #0F172A, stop:0.5 #0C4A6E, stop:1 #0EA5E9);
                    border-radius: 20px;
                """)
            central_picture.setText("🏥")
            central_picture.setStyleSheet(central_picture.styleSheet() + "font-size: 120px; color: white;")
        else:
            central_picture.setPixmap(pixmap)

  
            

        cards_row.addStretch()
        cards_row.addWidget(Ref_Btn)
        layout.addLayout(cards_row)
        layout.addWidget(central_picture, alignment=Qt.AlignCenter)
        
        layout.addStretch()
        self.setWidget(container)
        