from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit,
    QVBoxLayout, QHBoxLayout,
    QScrollArea, QGroupBox, QGridLayout, QToolButton, QComboBox, QDialog, QDateEdit, QTableWidget, QHeaderView, QAbstractItemView, QTableWidgetItem, QTextEdit
)
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import Qt, QSize, QDate
from Structuring import *

############################################################################################################################################################################################################################################################################################################

class New_Patient_Input(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(600,350,1200,850)
        self.setWindowTitle("New Patient Registration")
        self.setFixedSize(1200,850)
        self.setStyleSheet("background-color:white;")
        # 1. Main Layout (Vertical)
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(0)
        
        # 2. Title Section
        self.title = QLabel("👨👩 Patients Registration")
        self.title.setAlignment(Qt.AlignCenter)
        # Applying some basic CSS for a better look
        self.title.setStyleSheet("font-size: 40px; font-weight: bold; margin: 10px;")
        self.main_layout.addWidget(self.title)

        # 3. Form Layout for Inputs
        self.form_layout = QFormLayout()
        self.form_layout.setSpacing(20) # Space between rows

        # Information Labels
        self.fname = QLabel("First Name:")
        self.fname.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.lname = QLabel("Last Name:")
        self.lname.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.birth = QLabel("Birth Date:")
        self.birth.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.gndr = QLabel("Gender:")
        self.gndr.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.mail = QLabel("Email:")
        self.mail.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.External_Cons= QLabel("With External Consultation:")
        self.External_Cons.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.Med_History = QLabel("Medical History")
        self.Med_History.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.ph_number = QLabel("Phone Number:")
        self.ph_number.setStyleSheet("color:black;font-weight:bold;font-size:25px;")

        # Creating input fields
        self.first_name = QLineEdit()
        self.first_name.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.last_name = QLineEdit()
        self.last_name.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.birthdate = QDateEdit()
        self.birthdate.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.birthdate.setCalendarPopup(True)  # Enables calendar dropdown
        self.birthdate.setDate(QDate.currentDate())
        self.birthdate.setDisplayFormat("yyyy-MM-dd")
        self.gender = QComboBox()
        self.gender.addItems(["Male","Female"])
        self.gender.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.email = QLineEdit()
        self.email.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.External_Consultation = QComboBox()
        self.External_Consultation.addItems(["Yes","No"])
        self.External_Consultation.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.phone = QLineEdit()
        self.phone.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.Medical_History = QLineEdit()
        self.Medical_History.setPlaceholderText("if no diseases, set none")
        self.Medical_History.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")

        # Adding rows to the form
        self.form_layout.addRow(self.fname, self.first_name)
        self.form_layout.addRow(self.lname, self.last_name)
        self.form_layout.addRow(self.birth, self.birthdate)
        self.form_layout.addRow(self.gndr, self.gender)
        self.form_layout.addRow(self.mail, self.email)
        self.form_layout.addRow(self.External_Cons, self.External_Consultation)
        self.form_layout.addRow(self.Med_History, self.Medical_History)
        self.form_layout.addRow(self.ph_number, self.phone)

        self.main_layout.addLayout(self.form_layout)

        # 4. Submit Button
        self.btn_submit = QPushButton("Register Now")
        self.btn_submit.setHeight = 40
        self.btn_submit.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-weight: bold;
                font-size: 25px;
                padding: 15px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        self.btn_submit.clicked.connect(self.handle_registration)
        self.main_layout.setSpacing(20)
        self.main_layout.addWidget(self.btn_submit)

        # Final Window Settings
        self.setLayout(self.main_layout)
        self.setMinimumWidth(400)

    def handle_registration(self):
        # Basic logic to capture data
        data = {
            "First Name": self.first_name.text(),
            "Last Name": self.last_name.text(),
            "Birth Date": self.birthdate.text(),
            "Gender": self.gender.currentText(),
            "Email": self.email.text(),
            "Medical History": self.Medical_History.text(),
            "External Consultation": self.External_Consultation.currentText(),
            "Phone Number": self.phone.text()
        }
        print(f"Registering user: \n{data['First Name']}\n{data['Last Name']}\n{data['Birth Date']}\n{data['Gender']}\n{data['Email']}\n{data['External Consultation']}\n{data['Medical History']}\n{data['Phone Number']}")
        # You would typically add validation or database logic here

############################################################################################################################################################################################################################################################################################################        

class PatientDetailDialog(QDialog):
    def __init__(self, user_data, parent=None):
        super().__init__(parent)
        self.user_data = user_data
    
        self.setWindowTitle("User Details")
        self.setFixedSize(900, 600) # Increased height for better visibility
        self.setStyleSheet("background-color: white;")
        
        self.main_layout = QVBoxLayout()

        # Form style
        form = QFormLayout()
        form.setSpacing(15)
        self.inputs = {}
        
        for key, value in self.user_data.items():
            label = QLabel(str(key))
            label.setStyleSheet("color:black; font-weight:bold; font-size:20px;")
            
            line_edit = QLineEdit(str(value))
            # Standard style for read-only
            line_edit.setStyleSheet("""
                background-color: #f2f2f2; color: #555; padding: 8px; 
                border-radius: 10px; font-weight: bold; font-size: 20px; 
                border: 2px solid #ccc;
            """)
            line_edit.setReadOnly(True) 
            form.addRow(label, line_edit)
            self.inputs[key] = line_edit

        self.main_layout.addLayout(form)

        # Buttons Section
        self.btn_layout = QVBoxLayout()
        self.btn_push = QPushButton("Push to Queue")
        self.btn_delete = QPushButton("Delete User")
        self.btn_edit = QPushButton("Edit Info")
        self.btn_save = QPushButton("Save Changes")
        
        self.btn_save.setVisible(False) 
        self.btn_save.setStyleSheet("""
            QPushButton { background-color: #2ecc71; color: white; padding: 10px; border-radius: 8px; font-weight: bold; font-size:20px;}
            QPushButton:hover { background-color: #27ae60; }
        """)

        self.btn_delete.setStyleSheet("""
            QPushButton { background-color: #e74c3c; color: white; padding: 10px; border-radius: 8px; font-weight: bold; font-size:20px;}
            QPushButton:hover { background-color: #c0392b; }
        """)
        
        self.btn_edit.setStyleSheet("""
            QPushButton { background-color: #3498db; color: white; padding: 10px; border-radius: 8px; font-weight: bold; font-size:20px;}
            QPushButton:hover { background-color: #2980b9; }
        """)

        self.btn_push.setStyleSheet("""
            QPushButton { background-color: #EDE037; color: white; padding: 10px; border-radius: 8px; font-weight: bold; font-size:20px;}
            QPushButton:hover { background-color: #58ED37; }
        """)

        # Connect signals
        self.btn_delete.clicked.connect(self.confirm_delete)
        self.btn_edit.clicked.connect(self.enable_editing)
        self.btn_save.clicked.connect(self.save_changes) # Fixed: Re-enabled


        self.btn_layout.addWidget(self.btn_push)
        self.btn_layout.addWidget(self.btn_edit)
        self.btn_layout.addWidget(self.btn_save)
        self.btn_layout.addWidget(self.btn_delete)

        self.main_layout.addLayout(self.btn_layout)
        self.setLayout(self.main_layout)

    def enable_editing(self):
        """Unlocks the fields and highlights them."""
        for key, field in self.inputs.items():
            if key != "Username": # Typically IDs stay locked
                field.setReadOnly(False)
                field.setStyleSheet("""
                    background-color: white; color: black; padding: 8px; 
                    border-radius: 10px; font-weight: bold; font-size: 20px; 
                    border: 4px solid #3498db;
                """)
        
        self.btn_edit.setVisible(False)
        self.btn_save.setVisible(True)

    def save_changes(self):
        """Updates the dictionary and tells the parent to refresh."""
        for field, widget in self.inputs.items():
            self.user_data[field] = widget.text()
        
        QMessageBox.information(self, "Success", "User information updated!")
        self.done(1) # Return success code

    def confirm_delete(self):
        reply = QMessageBox.question(self, 'Confirm Deletion', f"Delete This Record permanently?",QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.done(8) # Return delete code

class Patient_View_Search_Delete(QWidget):
    def __init__(self):
        super().__init__()
        self.data = [
            {"FirstName": "Debouze", "LastName": "Adnane", "Email": "adnane@gmail.com", "Medical History": "none", "External Consultation": "No", "Phone": "0669889021"},
            {"FirstName": "Benabbas", "LastName": "Abderrahmen", "Email": "abderrahmen@gmail.com", "Medical History": "fiver", "External Consultation": "No", "Phone": "0512569854"},
        ]
        
        self.setWindowTitle("View/Search/Update for Patient")
        self.setStyleSheet("background-color:white")
        self.setFixedSize(1700, 800)
        self.main_layout = QVBoxLayout()

        self.title = QLabel("👨👩 Patient General View 🔍")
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
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Full Name", "Email", "Phone"])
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
            self.table.setItem(row, 1, QTableWidgetItem(user["Email"]))
            self.table.setItem(row, 2, QTableWidgetItem(user["Phone"]))

    def filter_table(self):
        text = self.search_input.text().lower()
        # Fix 1: search by FirstName/LastName and Email instead of non-existent "Username"
        filtered = [
            u for u in self.data
            if text in u["FirstName"].lower()
            or text in u["LastName"].lower()
            or text in u["Email"].lower()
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
        
        dialog = PatientDetailDialog(user_info, self)
        result = dialog.exec_()
        
        if result == 8:  # Deletion
            self.data.remove(user_info)
        
        self.filter_table()

############################################################################################################################################################################################################################################################################################################

class PatientCard(QFrame):
    def __init__(self, name, patient_id, status):
        super().__init__()
        self.setFixedSize(360, 250)
        self.initUI(name, patient_id, status)

    def initUI(self, name, patient_id, status):
        layout = QVBoxLayout()
        
        # Color mapping based on status
        colors = {
            "waiting": "#2ecc71",      # Green
            "in-treatment": "#e67e22", # Orange
            "discharged": "#e74c3c"    # Red
        }
        bg_color = colors.get(status.lower(), "#95a5a6")

        # Styling the card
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

        # UI Elements
        icon_label = QLabel("👤")
        icon_label.setFont(QFont("Arial", 40))
        icon_label.setAlignment(Qt.AlignCenter)

        name_label = QLabel(name)
        name_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        name_label.setAlignment(Qt.AlignCenter)

        id_label = QLabel(f"ID: {patient_id}")
        id_label.setFont(QFont("Segoe UI", 11))
        id_label.setAlignment(Qt.AlignCenter)

        status_label = QLabel(status.upper())
        status_label.setFont(QFont("Segoe UI", 10, QFont.Bold))
        status_label.setStyleSheet("background-color: white; border-radius: 5px; padding: 2px;")
        status_label.setAlignment(Qt.AlignCenter)

        layout.addWidget(icon_label)
        layout.addWidget(name_label)
        layout.addWidget(id_label)
        layout.addStretch()
        layout.addWidget(status_label)
        self.setLayout(layout)

class Patients_Queue_Vision(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Patient View Queue")
        self.setStyleSheet("background-color:white;")
        self.setGeometry(450,150,2000,1000)
        self.setFixedSize(2000,1000)
        self.initUI()

    def initUI(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Header
        header = QLabel("👨👩 Available Patients")
        header.setFont(QFont("Segoe UI", 25, QFont.Bold))
        header.setStyleSheet("color: black; margin-bottom: 10px; border: 5px solid black; border-radius: 15px; padding: 10px")
        header.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header)

        # Scroll Area Setup
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")
        
        container = QWidget()
        self.grid = QGridLayout(container)
        self.grid.setSpacing(20)
        self.grid.setAlignment(Qt.AlignLeft | Qt.AlignTop)

        # Mock Data - In a real app, this would come from a database
        patients = [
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

        # Adding cards to grid
        cols = 5
        for index, [name, pid, status] in enumerate(patients):
            card = PatientCard(name, pid, status)
            self.grid.addWidget(card, index // cols, index % cols)

        scroll.setWidget(container)
        main_layout.addWidget(scroll)

class Patient_Management(QScrollArea):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 2300, 1250)
        self.setFixedSize(2300,1250)
        #self.setStyleSheet("QScrollArea { border: none; background: #F8FAFC; }")
        self.setStyleSheet("background-color:white;")

        self.child_windows = []  # Keep references to prevent garbage collection

        container = QWidget()
        container.setStyleSheet("background: white;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(90)

        # Header
        layout.addWidget(SectionTitle("👨👩 Patients"))

        doctor_label = QLabel("👨👩 Patients Management")
        doctor_label.setStyleSheet("color: black; font-size: 40px; font-weight: bold; border: 5px solid black; border-radius: 25px; padding: 20px;")
        layout.addWidget(doctor_label)

        # Action buttons
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(12)
        btn_row_1.addWidget(ActionButton("➕👨👩Add New",     "#0369A1", on_click=self.open_patient_input))
        btn_row_1.addWidget(ActionButton("📋🔍 View & Update",   "#16A34A", on_click=self.open_patient_view))
        btn_row_1.addWidget(ActionButton("🚻🔍View Queue",   "#E21223", on_click=self.open_patient_queue))
        btn_row_1.addStretch()
        layout.addLayout(btn_row_1)

        layout.addStretch()
        self.setWidget(container)
        self.show()

    def open_patient_input(self):
        window = New_Patient_Input()
        self.child_windows.append(window)
        window.show() 

    def open_patient_view(self):
        window = Patient_View_Search_Delete()
        self.child_windows.append(window)
        window.show()

    def open_patient_queue(self):
        window = Patients_Queue_Vision()
        self.child_windows.append(window)
        window.show()           

############################################################################################################################################################################################################################################################################################################

class New_Emergency_Input(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(600,350,1200,850)
        self.setWindowTitle("New Emergency Visit Registration")
        self.setFixedSize(1200,850)
        self.setStyleSheet("background-color:white;")
        # 1. Main Layout (Vertical)
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(0)
        
        # 2. Title Section
        self.title = QLabel("🚑🦽 Emergency Visit Registration")
        self.title.setAlignment(Qt.AlignCenter)
        # Applying some basic CSS for a better look
        self.title.setStyleSheet("font-size: 40px; font-weight: bold; margin: 10px;")
        self.main_layout.addWidget(self.title)

        # 3. Form Layout for Inputs
        self.form_layout = QFormLayout()
        self.form_layout.setSpacing(20) # Space between rows

        # Information Labels
        self.fname = QLabel("First Name of Patient:")
        self.fname.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.lname = QLabel("Last Name of Patient:")
        self.lname.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.ag = QLabel("Age")
        self.ag.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.gndr = QLabel("Gender:")
        self.gndr.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.symptoms= QLabel("Declared Symptoms:")
        self.symptoms.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.vitals= QLabel("Vital factors")
        self.vitals.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        

        # Creating input fields
        self.first_name = QLineEdit()
        self.first_name.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.first_name.setPlaceholderText("if the first name is unknown, set unknown")
        self.last_name = QLineEdit()
        self.last_name.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.last_name.setPlaceholderText("if the last name is unknown, set unknown")
        self.gender = QComboBox()
        self.gender.addItems(["Male","Female"])
        self.gender.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.age = QLineEdit()
        self.age.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.age.setPlaceholderText("if the age is unknown, set unknown")
        self.declared_symptoms = QTextEdit()
        self.declared_symptoms.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.declared_symptoms.setPlaceholderText("if the symptoms are unknown, set unknown")
        

        # --- NEW VITAL FIELDS ---
        # Container layout for vitals
        self.vitals_container = QHBoxLayout()
        vitals_style = "background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:20px;border:2px solid black;"

        self.temp = QLineEdit()
        self.temp.setPlaceholderText("Temp (°C)")
        self.temp.setStyleSheet(vitals_style)

        self.heart_rate = QLineEdit()
        self.heart_rate.setPlaceholderText("HR (BPM)")
        self.heart_rate.setStyleSheet(vitals_style)

        self.bp = QLineEdit()
        self.bp.setPlaceholderText("BP (mmHg)")
        self.bp.setStyleSheet(vitals_style)

        self.oxygen = QLineEdit()
        self.oxygen.setPlaceholderText("SpO2 (%)")
        self.oxygen.setStyleSheet(vitals_style)

        # Add fields to the horizontal layout
        self.vitals_container.addWidget(self.temp)
        self.vitals_container.addWidget(self.heart_rate)
        self.vitals_container.addWidget(self.bp)
        self.vitals_container.addWidget(self.oxygen)


        # Adding rows to the form
        self.form_layout.addRow(self.fname, self.first_name)
        self.form_layout.addRow(self.lname, self.last_name)
        self.form_layout.addRow(self.ag, self.age)
        self.form_layout.addRow(self.gndr, self.gender)
        self.form_layout.addRow(self.symptoms, self.declared_symptoms)
        self.form_layout.addRow(self.vitals, self.vitals_container)

        self.main_layout.addLayout(self.form_layout)

        # 4. Submit Button
        self.btn_submit = QPushButton("Register Now")
        self.btn_submit.setHeight = 40
        self.btn_submit.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-weight: bold;
                font-size: 25px;
                padding: 15px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        self.btn_submit.clicked.connect(self.handle_registration)
        self.main_layout.setSpacing(20)
        self.main_layout.addWidget(self.btn_submit)

        # Final Window Settings
        self.setLayout(self.main_layout)
        self.setMinimumWidth(400)

    def handle_registration(self):
        # Basic logic to capture data
        data = {
            "First Name of Patient": self.first_name.text(),
            "Last Name of Patient": self.last_name.text(),
            "Age": self.age.text(),
            "Gender": self.gender.currentText(),
            "Declared Symptoms": self.declared_symptoms.toPlainText(),
            "Vital Factors": {
                "Temperature": self.temp.text(),
                "Heart Rate": self.heart_rate.text(),
                "Blood Pressure": self.bp.text(),
                "Oxygen Level": self.oxygen.text()
            }
        }
        print(f"Registering user: \n{data['First Name of Patient']}\n{data['Last Name of Patient']}\n{data['Age']}\n{data['Gender']}\n{data['Declared Symptoms']}")
        # Accessing nested vital data
        v = data["Vital Factors"]
        print(f"Vitals -> Temp: {v['Temperature']}°C, HR: {v['Heart Rate']} BPM, BP: {v['Blood Pressure']}, SpO2: {v['Oxygen Level']}%")
        # You would typically add validation or database logic here

############################################################################################################################################################################################################################################################################################################        

############################################################################################################################################################################################################################################################################################################

class EmergencyDetailDialog(QDialog):
    def __init__(self, user_data, parent=None):
        super().__init__(parent)
        self.user_data = user_data
    
        self.setWindowTitle("Emergency Visits Details")
        self.setFixedSize(900, 750) # Increased height for the new sections
        self.setStyleSheet("background-color: white;")
        
        self.main_layout = QVBoxLayout()
        self.inputs = {}
        self.vital_inputs = {} # Separate dictionary for nested vitals

        # 1. Basic Info Section
        basic_group = QGroupBox()
        basic_group.setStyleSheet("QGroupBox { font-size: 22px; font-weight: bold; color: #2c3e50; margin-top: 20px; }")
        basic_form = QFormLayout()
        
        for key in ["FirstName", "LastName", "Age", "Gender"]:
            line_edit = self._create_styled_edit(self.user_data.get(key, ""))
            basic_form.addRow(self._create_styled_label(key), line_edit)
            self.inputs[key] = line_edit
        
        basic_group.setLayout(basic_form)
        self.main_layout.addWidget(basic_group)

        # 2. Symptoms Section
        symptoms_group = QGroupBox("Declared Symptoms")
        symptoms_group.setStyleSheet("QGroupBox { font-size: 22px; font-weight: bold; color: #e67e22; }")
        symptoms_layout = QVBoxLayout()
        
        # Joining list into a string for the QLineEdit
        symptoms_text = ", ".join(self.user_data.get("Declared Symptoms", []))
        self.symptoms_edit = self._create_styled_edit(symptoms_text)
        symptoms_layout.addWidget(self.symptoms_edit)
        
        symptoms_group.setLayout(symptoms_layout)
        self.main_layout.addWidget(symptoms_group)

        # 3. Vital Factors Section (Grid-like structure)
        vitals_group = QGroupBox("Vital Factors")
        vitals_group.setStyleSheet("QGroupBox { font-size: 22px; font-weight: bold; color: #c0392b; }")
        vitals_form = QFormLayout()
        vitals_form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
        
        vitals_data = self.user_data.get("Vital Factors", {})
        for v_key, v_val in vitals_data.items():
            v_edit = self._create_styled_edit(str(v_val))
            vitals_form.addRow(self._create_styled_label(f"{v_key}:"), v_edit)
            self.vital_inputs[v_key] = v_edit

        vitals_group.setLayout(vitals_form)
        self.main_layout.addWidget(vitals_group)

        # Buttons Section
        self.btn_layout = QHBoxLayout()
        self.btn_delete = QPushButton("Delete Visit")
        self.btn_edit = QPushButton("Edit Info")
        self.btn_save = QPushButton("Save Changes")
        
        self.btn_save.setVisible(False) 
        
        # Styles
        self.btn_save.setStyleSheet("background-color: #2ecc71; color: white; padding: 10px; border-radius: 8px; font-weight: bold; font-size:20px;")
        self.btn_delete.setStyleSheet("background-color: #e74c3c; color: white; padding: 10px; border-radius: 8px; font-weight: bold; font-size:20px;")
        self.btn_edit.setStyleSheet("background-color: #3498db; color: white; padding: 10px; border-radius: 8px; font-weight: bold; font-size:20px;")

        self.btn_delete.clicked.connect(self.confirm_delete)
        self.btn_edit.clicked.connect(self.enable_editing)
        self.btn_save.clicked.connect(self.save_changes)

        self.btn_layout.addWidget(self.btn_edit)
        self.btn_layout.addWidget(self.btn_save)
        self.btn_layout.addWidget(self.btn_delete)

        self.main_layout.addLayout(self.btn_layout)
        self.setLayout(self.main_layout)

    def _create_styled_label(self, text):
        lbl = QLabel(text)
        lbl.setStyleSheet("color:black; font-weight:bold; font-size:18px;")
        return lbl

    def _create_styled_edit(self, text):
        edit = QLineEdit(str(text))
        edit.setStyleSheet("""
            background-color: #f2f2f2; color: #555; padding: 6px; 
            border-radius: 6px; font-weight: bold; font-size: 18px; 
            border: 1px solid #ccc;
        """)
        edit.setReadOnly(True)
        return edit

    def enable_editing(self):
        """Unlocks all fields and highlights them."""
        target_style = """
            background-color: white; color: black; padding: 6px; 
            border-radius: 6px; font-weight: bold; font-size: 18px; 
            border: 2px solid #3498db;
        """
        # Unlock basic info
        for field in self.inputs.values():
            field.setReadOnly(False)
            field.setStyleSheet(target_style)
        
        # Unlock symptoms
        self.symptoms_edit.setReadOnly(False)
        self.symptoms_edit.setStyleSheet(target_style)

        # Unlock vitals
        for field in self.vital_inputs.values():
            field.setReadOnly(False)
            field.setStyleSheet(target_style)
        
        self.btn_edit.setVisible(False)
        self.btn_save.setVisible(True)

    def save_changes(self):
        # Save basic info
        for key, widget in self.inputs.items():
            self.user_data[key] = widget.text()
        
        # Save symptoms (split back to list)
        s_list = [s.strip() for s in self.symptoms_edit.text().split(",") if s.strip()]
        self.user_data["Declared Symptoms"] = s_list

        # Save vitals
        for key, widget in self.vital_inputs.items():
            try:
                # Convert back to number if possible
                val = widget.text()
                self.user_data["Vital Factors"][key] = float(val) if '.' in val else int(val)
            except ValueError:
                self.user_data["Vital Factors"][key] = widget.text()
        
        QMessageBox.information(self, "Success", "Visit information updated!")
        self.done(1)

    def confirm_delete(self):
        reply = QMessageBox.question(self, 'Confirm Deletion', f"Delete This Record permanently?",QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.done(8)

# Note: The Emergency_View_Search_Delete class remains largely the same 
# but will now benefit from the improved dialog structure.

class Emergency_View_Search_Delete(QWidget):
    def __init__(self):
        super().__init__()
        self.data = [
            {"FirstName": "Debouze", "LastName": "Adnane", "Age": 22, "Gender": "male", "Declared Symptoms":["feaver", "Headashe"], "Vital Factors":{"Temp":40, "HR":45, "BP":22, "SpO2":50}},
            {"FirstName": "Benabbas", "LastName": "Abderrahmen", "Age": 25, "Gender": "male", "Declared Symptoms":["feaver", "Headashe"], "Vital Factors":{"Temp":40, "HR":45, "BP":22, "SpO2":50}},
        ]
        
        self.setWindowTitle("View/Search/Update for Emergency Visits")
        self.setStyleSheet("background-color:white")
        self.setFixedSize(1700, 800)
        self.main_layout = QVBoxLayout()

        self.title = QLabel("🚑👨‍🦽 Emergency Visits General View 🔍")
        self.title.setStyleSheet("font-size: 40px; font-weight: bold; margin: 10px;")
        self.title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(self.title)

        # Search Section
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setStyleSheet("padding:8px; border-radius:10px; font-weight:bold; font-size:25px; border:4px solid black;")
        self.search_input.setPlaceholderText("Search for Visit...")  # Fix 0: was "Doctor"
        self.search_input.textChanged.connect(self.filter_table)

        self.search_label = QLabel("Search 🔍:")
        self.search_label.setStyleSheet("font-weight:bold; font-size:30px;")
        search_layout.addWidget(self.search_label)
        search_layout.addWidget(self.search_input)
        self.main_layout.addLayout(search_layout)

        # Table Section
        self.table = QTableWidget()
        self.table.setStyleSheet("font-size:25px;font-weight:bold;")
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Full Name", "Gender", "Age"])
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
            self.table.setItem(row, 1, QTableWidgetItem(user["Gender"]))
            self.table.setItem(row, 2, QTableWidgetItem(str(user["Age"])))

    def filter_table(self):
        text = self.search_input.text().lower()
        # Fix 1: search by FirstName/LastName and Email instead of non-existent "Username"
        filtered = [
            u for u in self.data
            if text in u["FirstName"].lower()
            or text in u["LastName"].lower()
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
        
        dialog = EmergencyDetailDialog(user_info, self)
        result = dialog.exec_()
        
        if result == 8:  # Deletion
            self.data.remove(user_info)
        
        self.filter_table()

class Emergency(QScrollArea):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 2300, 1250)
        self.setFixedSize(2300,1250)
        #self.setStyleSheet("QScrollArea { border: none; background: #F8FAFC; }")
        self.setStyleSheet("background-color:white;")

        self.child_windows = []  # Keep references to prevent garbage collection

        container = QWidget()
        container.setStyleSheet("background: white;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(90)

        # Header
        layout.addWidget(SectionTitle("🚑🦽 Emergency"))

        Emergency_label = QLabel("🚑⚠️ Emergency Management")
        Emergency_label.setStyleSheet("color: black; font-size: 40px; font-weight: bold; border: 5px solid black; border-radius: 25px; padding: 20px;")
        layout.addWidget(Emergency_label)

        # Action buttons
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(12)
        btn_row_1.addWidget(ActionButton("➕🚑  Add New",        "#0369A1", on_click=self.open_emergency_input))
        btn_row_1.addWidget(ActionButton("📋🔍 View & Update",   "#16A34A", on_click=self.open_emergency_view))
        btn_row_1.addStretch()
        layout.addLayout(btn_row_1)

        ai_label = QLabel("🤖💡 Help with AI")
        ai_label.setStyleSheet("color: black; font-size: 40px; font-weight: bold; border: 5px solid black; border-radius: 25px; padding: 20px;")
        layout.addWidget(ai_label)

        btn_row_2 = QHBoxLayout()
        btn_row_2.setSpacing(12)

        btn_row_2.addWidget(ActionButton("🤖🔍 Check Disease",   "#16A34A"))
        btn_row_2.addWidget(ActionButton("🤖🔍 Check Risk Level",  "#E3F307"))
        btn_row_2.addStretch()
        layout.addLayout(btn_row_2)

        layout.addStretch()
        self.setWidget(container)
        self.show()

    def open_emergency_input(self):
        window = New_Emergency_Input()
        self.child_windows.append(window)
        window.show() 

    def open_emergency_view(self):
        window = Emergency_View_Search_Delete()
        self.child_windows.append(window)   
        window.show()    


############################################################################################################################################################################################################################################################################################################

class BedWidget(QToolButton):
    def __init__(self, bed_id, room_num, status):
        super().__init__()
        self.bed_id = bed_id
        self.room_num = room_num
        self.status = status # 'available' or 'occupied'
        
        self.setFixedSize(120, 140)
        self.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
        
        # UI Styling
        self.setText(f"Bed {self.bed_id}\n({self.status})")
        self.setIconSize(QSize(64, 64))

        # Load an icon (Standard icon used here as a placeholder)
        self.setIcon(QIcon("assets/bed_icon.png"))
        self.update_style()

    def update_style(self):
        color = "#2ecc71" if self.status == "available" else "#e74c3c"
        self.setStyleSheet(f"""
            QToolButton {{
                border: 3px solid {color};
                border-radius: 10px;
                background-color: white;
                font-weight: bold;
            }}
            QToolButton:hover {{
                background-color: #f0f0f0;
            }}
        """)

class BedDetailsDialog(QDialog):
    def __init__(self, bed_widget):
        super().__init__()
        self.bed = bed_widget
        self.setWindowTitle(f"Manage Bed {self.bed.bed_id}")
        self.setStyleSheet("background-color:white;")
        self.setFixedSize(500,300)
        
        layout = QVBoxLayout()
        
        self.info_label = QLabel(f"Room: {self.bed.room_num}\nStatus: {self.bed.status}")
        self.info_label.setStyleSheet("font-size:25px;font-weight:bold;")
        layout.addWidget(self.info_label)
        
        # Update Functionality
        self.status_combo = QComboBox()
        self.status_combo.addItems(["available", "occupied"])
        self.status_combo.setStyleSheet("background-color:white;color:black;padding:5px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.status_combo.setCurrentText(self.bed.status)
        change_status_label = QLabel("Change Status:")
        change_status_label.setStyleSheet("font-size:25px;font-weight:bold;")
        layout.addWidget(change_status_label)
        layout.addWidget(self.status_combo)
        
        self.update_btn = QPushButton("Update")
        self.update_btn.setStyleSheet("background-color:green;color:white;font-weight:bold;font-size:20px;border-radius:5px;padding:8px;")
        
        layout.addWidget(self.update_btn)
        
        self.setLayout(layout)

class Bed_View_Search(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setFixedSize(1300,750)
        self.setStyleSheet("background-color:white;")
        main_layout = QVBoxLayout(self)
        
        # --- Search Bar Section ---
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setStyleSheet("padding:8px; border-radius:10px; font-weight:bold; font-size:25px; border:4px solid black;")
        self.search_input.setPlaceholderText("Search by Room or Bed Number...")
        self.search_input.textChanged.connect(self.filter_beds)
        self.search_label = QLabel("Search 🔍:")
        self.search_label.setStyleSheet("font-weight:bold; font-size:30px;")
        search_layout.addWidget(self.search_label) 
        search_layout.addWidget(self.search_input)
        main_layout.addLayout(search_layout)

        # --- Scroll Area for Rooms ---
        self.scroll = QScrollArea()
        self.scroll_content = QWidget()
        self.rooms_layout = QVBoxLayout(self.scroll_content)
        self.scroll.setWidgetResizable(True)
        self.scroll.setWidget(self.scroll_content)
        main_layout.addWidget(self.scroll)

        # Mock Data: Rooms and their beds
        self.data = {
            "Room 101": [{"id": "101-A", "status": "available"}, {"id": "101-B", "status": "occupied"}],
            "Room 102": [{"id": "102-A", "status": "available"}],
            "Room 103": [{"id": "103-A", "status": "occupied"}, {"id": "103-B", "status": "occupied"}, {"id": "103-C", "status": "occupied"}, {"id": "103-D", "status": "available"}, {"id": "103-E", "status": "occupied"}, {"id": "103-F", "status": "available"}],
            "Room 104": [{"id": "104-A", "status": "available"}, {"id": "104-B", "status": "available"}],
            "Room 105": [{"id": "105-A", "status": "occupied"}, {"id": "105-B", "status": "occupied"}],
            "Room 106": [{"id": "106-A", "status": "occupied"}, {"id": "106-B", "status": "available"}]
        }
        self.load_beds()

    def load_beds(self):
        # Clear existing
        for i in reversed(range(self.rooms_layout.count())): 
            self.rooms_layout.itemAt(i).widget().setParent(None)

        for room, beds in self.data.items():
            group = QGroupBox(room)
            group.setStyleSheet("QGroupBox { font-size: 25px; font-weight: bold; margin-top: 10px; border:3px solid black; border-radius: 10px; padding:20px;}")
            grid = QGridLayout()
            
            for i, bed_info in enumerate(beds):
                bed_btn = BedWidget(bed_info['id'], room, bed_info['status'])
                bed_btn.clicked.connect(lambda ch, b=bed_btn: self.open_bed_details(b))
                grid.addWidget(bed_btn, 0, i)
            
            group.setLayout(grid)
            self.rooms_layout.addWidget(group)
        
        self.rooms_layout.addStretch()

    def open_bed_details(self, bed_widget):
        dialog = BedDetailsDialog(bed_widget)
        if dialog.exec_():
            pass # Handle logic after dialog closes if needed

    def filter_beds(self):
        # Basic filtering logic could be implemented here to hide/show groupboxes
        pass


class Assign_Beds(QScrollArea):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 2300, 1250)
        self.setFixedSize(2300,1250)
        #self.setStyleSheet("QScrollArea { border: none; background: #F8FAFC; }")
        self.setStyleSheet("background-color:white;")

        self.child_windows = []  # Keep references to prevent garbage collection

        container = QWidget()
        container.setStyleSheet("background: white;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(90)

        # Header
        layout.addWidget(SectionTitle("🚻🛌 Assigning Beds For Emergency Patients"))

        Emergency_label = QLabel("🛏️🛌 Bed Management")
        Emergency_label.setStyleSheet("color: black; font-size: 40px; font-weight: bold; border: 5px solid black; border-radius: 25px; padding: 20px;")
        layout.addWidget(Emergency_label)

        # Action buttons
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(12)
        btn_row_1.addWidget(ActionButton("🛏️🚹  Assign Bed",  "#0369A1"))
        btn_row_1.addWidget(ActionButton("📋🔍  View Update",   "#16A34A", on_click=self.open_bed_search_view))
        btn_row_1.addStretch()
        layout.addLayout(btn_row_1)

        layout.addStretch()
        self.setWidget(container)
        self.show()

    def open_bed_search_view(self):
        window=Bed_View_Search()
        self.child_windows.append(window)
        window.show()   

############################################################################################################################################################################################################################################################################################################

class Nurse_Profile(QWidget):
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
            ("Gender",  "Male"),
            ("Role",        "Nurse"),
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

class NurseDashboard(QScrollArea):
    def __init__(self):
        super().__init__()
        #self.setWidgetResizable(True)
        self.setStyleSheet("background-color:white;")
        #self.setStyleSheet("QScrollArea { border: none; background: #F8FAFC; }")

        container = QWidget()
        container.setStyleSheet("background: #F8FAFC;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(24)

        layout.addWidget(SectionTitle("Nurse Dashboard"))
        sub = QLabel("Ward tasks & patient care")
        sub.setStyleSheet("color: #94A3B8; font-size: 13px;")
        layout.addWidget(sub)

        # Stat cards
        cards_row = QHBoxLayout()
        cards_row.setSpacing(16)
        for icon, title, value, color in [
            ("🛏️", "Assigned Beds",    "18",  "#0369A1"),
            ("👨", "Total Patients",  "26",   "#DC2626"),
            ("🚑", "Emergency Patients",    "11",  "#D97706"),
            ("🚻", "Queue Patients",  "24",  "#16A34A"),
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
        