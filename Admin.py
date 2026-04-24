from PyQt5.QtWidgets import (
    QWidget, QPushButton, QLabel, QLineEdit,
    QVBoxLayout, QHBoxLayout, QScrollArea,QFormLayout, QTableWidget,QTableWidgetItem,QMessageBox, QAbstractItemView, QHeaderView, QDialog, QComboBox,
    QGridLayout, QGroupBox, QToolButton, QDateEdit, QMainWindow
)
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import Qt, QSize, QDate, QDateTime, QTimer
from Structuring import *

############################################################################################################################################################################################################################################################################################################

class New_Doctor_Input(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(600,350,1200,850)
        self.setWindowTitle("New Doctor Registration")
        self.setFixedSize(1200,850)
        self.setStyleSheet("background-color:white;")
        # 1. Main Layout (Vertical)
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(0)
        
        # 2. Title Section
        self.title = QLabel("👨‍⚕️👩‍⚕️ Doctor Registration")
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
        self.uname = QLabel("Username:")
        self.uname.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.passwd = QLabel("Password:")
        self.passwd.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.mail = QLabel("Email:")
        self.mail.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.job= QLabel("Speciality:")
        self.job.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.ph_number = QLabel("Phone Number:")
        self.ph_number.setStyleSheet("color:black;font-weight:bold;font-size:25px;")

        # Creating input fields
        self.username = QLineEdit()
        self.username.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.username.setPlaceholderText("the username must be unique")
        self.password = QLineEdit()
        self.password.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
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
        self.speciality = QComboBox()
        self.speciality.addItems(["General"])
        self.speciality.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.phone = QLineEdit()
        self.phone.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")

        # Adding rows to the form
        self.form_layout.addRow(self.fname, self.first_name)
        self.form_layout.addRow(self.lname, self.last_name)
        self.form_layout.addRow(self.birth, self.birthdate)
        self.form_layout.addRow(self.gndr, self.gender)
        self.form_layout.addRow(self.uname, self.username)
        self.form_layout.addRow(self.passwd, self.password)
        self.form_layout.addRow(self.mail, self.email)
        self.form_layout.addRow(self.job, self.speciality)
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
            "Username": self.username.text(),
            "Password": self.password.text(),
            "First Name": self.first_name.text(),
            "Last Name": self.last_name.text(),
            "Birth Date": self.birthdate.text(),
            "Gender": self.gender.currentText(),
            "Email": self.email.text(),
            "Speciality": self.speciality.currentText(),
            "Phone Number": self.phone.text()
        }
        print(f"Registering user: \n{data['Username']}\n{data['Password']}\n{data['First Name']}\n{data['Last Name']}\n{data['Birth Date']}\n{data['Gender']}\n{data['Email']}\n{data['Speciality']}\n{data['Phone Number']}")
        # You would typically add validation or database logic here

############################################################################################################################################################################################################################################################################################################

class New_Nurse_Input(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(600,350,1200,850)
        self.setWindowTitle("New Nurse Registration")
        self.setFixedSize(1200,850)
        self.setStyleSheet("background-color:white;")
        # 1. Main Layout (Vertical)
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(0)
        
        # 2. Title Section
        self.title = QLabel("👨‍🔬👩‍🔬 Nurse Registration")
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
        self.uname = QLabel("Username:")
        self.uname.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.passwd = QLabel("Password:")
        self.passwd.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.mail = QLabel("Email:")
        self.mail.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.ph_number = QLabel("Phone Number:")
        self.ph_number.setStyleSheet("color:black;font-weight:bold;font-size:25px;")

        # Creating input fields
        self.username = QLineEdit()
        self.username.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.username.setPlaceholderText("the username must be unique")
        self.password = QLineEdit()
        self.password.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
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
        self.speciality = QLineEdit()
        self.speciality.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.phone = QLineEdit()
        self.phone.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")

        # Adding rows to the form
        self.form_layout.addRow(self.fname, self.first_name)
        self.form_layout.addRow(self.lname, self.last_name)
        self.form_layout.addRow(self.birth, self.birthdate)
        self.form_layout.addRow(self.gndr, self.gender)
        self.form_layout.addRow(self.uname, self.username)
        self.form_layout.addRow(self.passwd, self.password)
        self.form_layout.addRow(self.mail, self.email)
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
            "Username": self.username.text(),
            "Password": self.password.text(),
            "First Name": self.first_name.text(),
            "Last Name": self.last_name.text(),
            "Birth Date": self.birthdate.text(),
            "Gender": self.gender.currentText(),
            "Email": self.email.text(),
            "Phone Number": self.phone.text()
        }
        print(f"Registering user: \n{data['Username']}\n{data['Password']}\n{data['First Name']}\n{data['Last Name']}\n{data['Birth Date']}\n{data['Gender']}\n{data['Email']}\n{data['Phone Number']}")

        # You would typically add validation or database logic here

############################################################################################################################################################################################################################################################################################################

class Doctor_View_Search_Delete(QWidget):
    def __init__(self):
        super().__init__()
        self.data = [
            {"Username": "AdnaneDZ", "FirstName": "Debouze", "LastName": "Adnane", "Email": "adnane@gmail.com","Password":"adnanedz", "Speciality": "General", "Phone": "0669889021"},
            {"Username": "BenabbasABD", "FirstName": "Benabbas", "LastName": "Abderrahmen", "Email": "abderrahmen@gmail.com","Password":"benabbas24", "Speciality": "General", "Phone": "0512569854"},
        ]
        
        self.setWindowTitle("View/Search/Update for Doctor")
        self.setStyleSheet("background-color:white")
        self.setFixedSize(1700, 800)
        self.main_layout = QVBoxLayout()

        self.title = QLabel("👨‍⚕️👩‍⚕️ Doctor General View 🔍")
        self.title.setStyleSheet("font-size: 40px; font-weight: bold; margin: 10px;")
        self.title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(self.title)

        # Search Section
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setStyleSheet("padding:8px; border-radius:10px; font-weight:bold; font-size:25px; border:4px solid black;")
        self.search_input.setPlaceholderText("Search for Doctor...")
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
        self.table.setHorizontalHeaderLabels(["Username", "Full Name", "Email","Speciality"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        # --- READ ONLY CONFIGURATION ---
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers) # This makes the row items read-only
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        
        self.table.doubleClicked.connect(self.open_detail)
        
        self.main_layout.addWidget(self.table)
        self.setLayout(self.main_layout)
        self.load_table_data(self.data)

    def load_table_data(self, dataset):
        self.table.setRowCount(len(dataset))
        for row, user in enumerate(dataset):
            self.table.setItem(row, 0, QTableWidgetItem(user["Username"]))
            self.table.setItem(row, 1, QTableWidgetItem(f"{user['FirstName']} {user['LastName']}"))
            self.table.setItem(row, 2, QTableWidgetItem(user["Email"]))
            self.table.setItem(row, 3, QTableWidgetItem(user["Speciality"]))

    def filter_table(self):
        text = self.search_input.text().lower()
        filtered = [u for u in self.data if text in u["Username"].lower() or text in u["Email"].lower()]
        self.load_table_data(filtered)

    def open_detail(self):
        current_row = self.table.currentRow()
        if current_row < 0: return
        
        username = self.table.item(current_row, 0).text()
        user_info = next(u for u in self.data if u["Username"] == username)
        
        dialog = DetailDialog(user_info, self)
        result = dialog.exec_()
        
        if result == 8: # Deletion
            self.data.remove(user_info)
        
        # Always refresh table to show updates or removals
        self.filter_table() 

class Nurse_View_Search_Delete(QWidget):
    def __init__(self):
        super().__init__()
        self.data = [
            {"Username": "WassimDZ", "FirstName": "Abdeladhim", "LastName": "Wassim", "Email": "wassim@gmail.com","Password":"wassimdz", "Phone": "0669889021"},
            {"Username": "BenabbasABD", "FirstName": "Benabbas", "LastName": "Abderrahmen", "Email": "abderrahmen@gmail.com","Password":"benabbas24", "Phone": "0512569854"},
        ]

        self.setWindowTitle("View/Search/Update for Nurse")
        self.setStyleSheet("background-color:white")
        self.setFixedSize(1700, 750)
        self.main_layout = QVBoxLayout()

        self.title = QLabel("👨‍🔬👩‍🔬 Nurse General View 🔍")
        self.title.setStyleSheet("font-size: 40px; font-weight: bold; margin: 10px;")
        self.title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(self.title)

        # Search Section
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setStyleSheet("padding:8px; border-radius:10px; font-weight:bold; font-size:25px; border:4px solid black;")
        self.search_input.setPlaceholderText("Search for Nurse...")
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
        self.table.setHorizontalHeaderLabels(["Username", "Full Name", "Email"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        # --- READ ONLY CONFIGURATION ---
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers) # This makes the row items read-only
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        
        self.table.doubleClicked.connect(self.open_detail)
        
        self.main_layout.addWidget(self.table)
        self.setLayout(self.main_layout)
        self.load_table_data(self.data)

    def load_table_data(self, dataset):
        self.table.setRowCount(len(dataset))
        for row, user in enumerate(dataset):
            self.table.setItem(row, 0, QTableWidgetItem(user["Username"]))
            self.table.setItem(row, 1, QTableWidgetItem(f"{user['FirstName']} {user['LastName']}"))
            self.table.setItem(row, 2, QTableWidgetItem(user["Email"]))

    def filter_table(self):
        text = self.search_input.text().lower()
        filtered = [u for u in self.data if text in u["Username"].lower() or text in u["Email"].lower()]
        self.load_table_data(filtered)

    def open_detail(self):
        current_row = self.table.currentRow()
        if current_row < 0: return
        
        username = self.table.item(current_row, 0).text()
        user_info = next(u for u in self.data if u["Username"] == username)
        
        dialog = DetailDialog(user_info, self)
        result = dialog.exec_()
        
        if result == 8: # Deletion
            self.data.remove(user_info)
        
        # Always refresh table to show updates or removals
        self.filter_table() 
               
############################################################################################################################################################################################################################################################################################################

class User_Management(QScrollArea):  # Changed from QMainWindow
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 2300, 1250)
        self.setFixedSize(2300, 1250)
        self.setStyleSheet("background-color:white;")

        self.windows = []  # Keep references to prevent garbage collection

        container = QWidget()
        container.setStyleSheet("background: white;")
        layout = QVBoxLayout(self) 
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(90)

        # Header
        layout.addWidget(SectionTitle("👨‍⚕️👩‍🔬 User Management"))
        
        doctor_label = QLabel("👨‍⚕️👩‍⚕️ Doctor Management")
        doctor_label.setStyleSheet("color: black; font-size: 40px; font-weight: bold; border: 5px solid black; border-radius: 25px; padding: 20px;")
        layout.addWidget(doctor_label)

        # Action buttons
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(12)
        btn_row_1.addWidget(ActionButton("➕👨‍⚕️  Add New", "#0369A1", on_click=self.open_doctor_input))
        btn_row_1.addWidget(ActionButton("📋🔍 View Update", "#16A34A", on_click=self.open_doctor_view))
        btn_row_1.addStretch()
        layout.addLayout(btn_row_1)

        nurse_label = QLabel("👨‍🔬👩‍🔬 Nurse Management")
        nurse_label.setStyleSheet("color: black; font-size: 40px; font-weight: bold; border: 5px solid black; border-radius: 25px; padding: 20px;")
        layout.addWidget(nurse_label)

        btn_row_2 = QHBoxLayout()
        btn_row_2.setSpacing(12)
        btn_row_2.addWidget(ActionButton("➕👩‍🔬  Add New", "#0369A1", on_click=self.open_nurse_input))
        btn_row_2.addWidget(ActionButton("📋🔍  View Update", "#16A34A", on_click=self.open_nurse_view))
        btn_row_2.addStretch()
        layout.addLayout(btn_row_2)

        layout.addStretch()
        self.setWidget(container)
        self.show()

    def open_doctor_input(self):
        window = New_Doctor_Input()
        self.windows.append(window)
        window.show()

    def open_nurse_input(self):
        window = New_Nurse_Input()
        self.windows.append(window)
        window.show()

    def open_doctor_view(self):
        window = Doctor_View_Search_Delete()
        self.windows.append(window)
        window.show()

    def open_nurse_view(self):
        window = Nurse_View_Search_Delete()
        self.windows.append(window)
        window.show()   

############################################################################################################################################################################################################################################################################################################

class SystemLogsDetailDialog(QDialog):
    def __init__(self, user_data, parent=None):
        super().__init__(parent)
        self.user_data = user_data
    
        self.setWindowTitle("Security Log Details")
        self.setFixedSize(900, 500)
        self.setStyleSheet("background-color: white;")
        
        self.main_layout = QVBoxLayout()

        form = QFormLayout()
        form.setSpacing(15)
        self.inputs = {}
        
        # Displaying the data fields
        for key, value in self.user_data.items():
            # We don't want to show the raw QDateTime objects in the QLineEdit directly
            display_value = value.toString("yyyy-MM-dd HH:mm:ss") if isinstance(value, QDateTime) else str(value)
            if value is None: display_value = "N/A (Active)"

            label = QLabel(str(key))
            label.setStyleSheet("color:black; font-weight:bold; font-size:18px;")
            
            line_edit = QLineEdit(display_value)
            line_edit.setStyleSheet("""
                background-color: #f2f2f2; color: #555; padding: 8px; 
                border-radius: 10px; font-weight: bold; font-size: 18px; 
                border: 2px solid #ccc;
            """)
            line_edit.setReadOnly(True) 
            form.addRow(label, line_edit)

        self.main_layout.addLayout(form)

        self.btn_delete = QPushButton("Delete Log Record")
        self.btn_delete.setStyleSheet("""
            QPushButton { background-color: #e74c3c; color: white; padding: 12px; border-radius: 8px; font-weight: bold; font-size:18px;}
            QPushButton:hover { background-color: #c0392b; }
        """)
        self.btn_delete.clicked.connect(self.confirm_delete)
        
        self.main_layout.addWidget(self.btn_delete)
        self.setLayout(self.main_layout)

    def confirm_delete(self):
        reply = QMessageBox.question(self, 'Confirm Deletion', "Delete this security record permanently?", 
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.done(8)

class View_System_Logs(QWidget):
    def __init__(self):
        super().__init__()
        
        # Real-world data uses QDateTime for math
        now = QDateTime.currentDateTime()
        self.data = [
            {"FirstName": "Debouze", "LastName": "Adnane", "Role": "Nurse", "Status": "Active", "LoginTime": now.addSecs(-3600), "LogoutTime": None},
            {"FirstName": "Benabbas", "LastName": "Abderrahmen", "Role": "Admin", "Status": "Active", "LoginTime": now.addSecs(-7200), "LogoutTime": None},
            {"FirstName": "Boulaksaa", "LastName": "Abderrahmen", "Role": "Doctor", "Status": "Inactive", "LoginTime": now.addSecs(-20000), "LogoutTime": now.addSecs(-14400)},
            {"FirstName": "Sellaoui", "LastName": "Oussama", "Role": "Nurse", "Status": "Active", "LoginTime": now.addSecs(-500), "LogoutTime": None},
            {"FirstName": "Abdelli", "LastName": "Amine", "Role": "Doctor", "Status": "Inactive", "LoginTime": now.addSecs(-86400), "LogoutTime": now.addSecs(-60000)}
        ]
        
        self.init_ui()
        
        # Timer to refresh the relative time ("2m ago") every 60 seconds
        self.refresh_timer = QTimer(self)
        self.refresh_timer.timeout.connect(self.filter_table)
        self.refresh_timer.start(60000)

    def init_ui(self):
        self.setWindowTitle("Hospital Security Audit Logs")
        self.setStyleSheet("background-color:white")
        self.setFixedSize(1700, 800)
        self.main_layout = QVBoxLayout()

        self.title = QLabel("👤🔍 System Security Logs")
        self.title.setStyleSheet("font-size: 35px; font-weight: bold; margin: 10px; color: #2c3e50;")
        self.title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(self.title)

        # Search Bar
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setStyleSheet("padding:8px; border-radius:10px; font-weight:bold; font-size:25px; border:4px solid black;")
        self.search_input.setPlaceholderText("Filter logs by name, role, or status...")
        self.search_input.textChanged.connect(self.filter_table)

        search_label = QLabel("Search:")
        search_label.setStyleSheet("font-weight:bold; font-size:30px;")
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_input)
        self.main_layout.addLayout(search_layout)

        # Table Construction
        self.table = QTableWidget()
        self.table.setStyleSheet("font-size:25px;font-weight:bold;")
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Full Name", "Role", "Current Status", "Last Seen", "Session Duration"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.doubleClicked.connect(self.open_detail)
        
        self.main_layout.addWidget(self.table)
        self.setLayout(self.main_layout)
        self.load_table_data(self.data)

    def format_time_ago(self, logout_time):
        if not logout_time:
            return "Active Now"
        
        secs = logout_time.secsTo(QDateTime.currentDateTime())
        if secs < 60: return "Just now"
        if secs < 3600: return f"{secs // 60}m ago"
        if secs < 86400: return f"{secs // 3600}h ago"
        return logout_time.toString("MM/dd/yyyy")

    def calculate_duration(self, login, logout):
        end_time = logout if logout else QDateTime.currentDateTime()
        total_secs = login.secsTo(end_time)
        
        hours = total_secs // 3600
        minutes = (total_secs % 3600) // 60
        return f"{hours}h {minutes}m"

    def load_table_data(self, dataset):
        self.table.setRowCount(len(dataset))
        for row, user in enumerate(dataset):
            # 1. Full Name
            self.table.setItem(row, 0, QTableWidgetItem(f"{user['FirstName']} {user['LastName']}"))
            
            # 2. Role
            self.table.setItem(row, 1, QTableWidgetItem(user["Role"]))
            
            # 3. Status with Color Coding
            status_item = QTableWidgetItem("● Online" if user["Status"] == "Active" else "● Offline")
            if user["Status"] == "Active":
                status_item.setForeground(QColor("#2ecc71")) # Green
            else:
                status_item.setForeground(QColor("#e74c3c")) # Red
            self.table.setItem(row, 2, status_item)
            
            # 4. Last Seen (Relative Time)
            last_seen = self.format_time_ago(user["LogoutTime"])
            self.table.setItem(row, 3, QTableWidgetItem(last_seen))
            
            # 5. Session Duration
            duration = self.calculate_duration(user["LoginTime"], user["LogoutTime"])
            self.table.setItem(row, 4, QTableWidgetItem(duration))

    def filter_table(self):
        text = self.search_input.text().lower()
        filtered = [
            u for u in self.data
            if text in u["FirstName"].lower()
            or text in u["LastName"].lower()
            or text in u["Role"].lower()
            or text in u["Status"].lower()
        ]
        self.load_table_data(filtered)

    def open_detail(self):
        current_row = self.table.currentRow()
        if current_row < 0: return
        
        full_name = self.table.item(current_row, 0).text()
        user_info = next(
            (u for u in self.data if f"{u['FirstName']} {u['LastName']}" == full_name),
            None
        )
        
        if user_info:
            dialog = SystemLogsDetailDialog(user_info, self)
            if dialog.exec_() == 8: # Delete signal
                self.data.remove(user_info)
                self.filter_table()                                 

class Settings(QScrollArea):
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
        layout.addWidget(SectionTitle("⚙️🔧 Settings"))

        system_label = QLabel("🕒🚻 System Logs & Activities")
        system_label.setStyleSheet("color: black; font-size: 40px;font-weight: bold;border:5px solid black;border-radius: 25px;padding: 20px;")
        #layout.setSpacing(200)
        layout.addWidget(system_label)

        # Action buttons
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(12)
        btn_row_1.addWidget(ActionButton("📋🔍 View System Logs",   "#16A34A", on_click=self.open_system_logs))
        btn_row_1.addStretch()
        layout.addLayout(btn_row_1)

        layout.addStretch()
        self.setWidget(container)
        self.show()
        

    def open_system_logs(self):
        window=View_System_Logs()
        self.child_windows.append(window)
        window.show()            

############################################################################################################################################################################################################################################################################################################

class New_Bed_Input(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(600,350,1200,450)
        self.setWindowTitle("New Bed Registration")
        self.setFixedSize(1200,450)
        self.setStyleSheet("background-color:white;")
        # 1. Main Layout (Vertical)
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(0)
        
        # 2. Title Section
        self.title = QLabel("🛏️🛌 Bed Registration")
        self.title.setAlignment(Qt.AlignCenter)
        # Applying some basic CSS for a better look
        self.title.setStyleSheet("font-size: 40px; font-weight: bold; margin: 10px;")
        self.main_layout.addWidget(self.title)

        # 3. Form Layout for Inputs
        self.form_layout = QFormLayout()
        self.form_layout.setSpacing(20) # Space between rows

        # Information Labels
        self.number = QLabel("Bed Number:")
        self.number.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.room_number = QLabel("Room Number:")
        self.room_number.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.bed_id = QLabel("Bed ID:")
        self.bed_id.setStyleSheet("color:black;font-weight:bold;font-size:25px;")
        self.sub = QLabel("Bed ID = Bed + Room Number-Leter, for Example: Bed 101-A")
        self.sub.setAlignment(Qt.AlignCenter)
        self.sub.setStyleSheet("color: black;font-size: 20px;font-weight:bold;")

        # Creating input fields
        self.number_input = QLineEdit()
        self.number_input.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.room_number_input = QLineEdit()
        self.room_number_input.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")
        self.bed_id_input = QLineEdit()
        self.bed_id_input.setStyleSheet("background-color:white;color:black;padding:8px;border-radius:10px;font-weight:bold;font-size:25px;border:4px solid black;")

        # Adding rows to the form
        self.form_layout.addRow(self.number, self.number_input)
        self.form_layout.addRow(self.room_number, self.room_number_input)
        self.form_layout.addRow(self.bed_id, self.bed_id_input)
        self.form_layout.addRow(self.sub)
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
            "number": self.number_input.text(),
            "room number": self.room_number_input.text()
        }
        print(f"Registering Bed: {data['number']}...")
        # You would typically add validation or database logic here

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
        
        btn_layout = QHBoxLayout()
        self.update_btn = QPushButton("Update")
        self.update_btn.setStyleSheet("background-color:green;color:white;font-weight:bold;font-size:20px;border-radius:5px;padding:8px;")
        self.delete_btn = QPushButton("Delete Bed")
        self.delete_btn.setStyleSheet("background-color:red;color:white;font-weight:bold;font-size:20px;border-radius:5px;padding:8px;")
        
        btn_layout.addWidget(self.update_btn)
        btn_layout.addWidget(self.delete_btn)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)

class Bed_View_Search_Delete(QWidget):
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
 

############################################################################################################################################################################################################################################################################################################

class Reports_Build(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(600,350,1200,700)
        self.setWindowTitle("Report Generation")
        self.setFixedSize(1200,700)
        self.setStyleSheet("background-color:white;")

############################################################################################################################################################################################################################################################################################################        

class Statistics_View(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(600,350,1200,700)
        self.setWindowTitle("📈📉 General Statistics")
        self.setFixedSize(1200,700)
        self.setStyleSheet("background-color:white;")

############################################################################################################################################################################################################################################################################################################                        

class General_Reports(QScrollArea):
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
        layout.addWidget(SectionTitle("📄🔍 General & Monitoring"))

        bed_label = QLabel("🛏️🛌 Beds Management")
        bed_label.setStyleSheet("color: black; font-size: 40px;font-weight: bold;border:5px solid black;border-radius: 25px;padding:20px;")
        #layout.setSpacing(200)
        layout.addWidget(bed_label)

        # Action buttons
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(12)
        btn_row_1.addWidget(ActionButton("➕🛏️ Add New", "#0369A1", on_click=self.open_bed_input))
        btn_row_1.addWidget(ActionButton("📋🔍 View Update",   "#16A34A", on_click=self.open_bed_view))
        btn_row_1.addStretch()
        layout.addLayout(btn_row_1)


        service_label = QLabel("⚙️🔧 General Service")
        service_label.setStyleSheet("color: black; font-size: 40px;font-weight: bold;border:5px solid black;border-radius: 25px;padding: 20px;")
        layout.addWidget(service_label)

        btn_row_2 = QHBoxLayout()
        btn_row_2.setSpacing(12)
        btn_row_2.addWidget(ActionButton("🧾🖊️ Build Report",     "#0369A1", on_click=self.open_report_build))
        btn_row_2.addWidget(ActionButton("📈🔍 View Statistics",   "#16A34A", on_click=self.open_statistics_view))
        btn_row_2.addStretch()
        layout.addLayout(btn_row_2)

        layout.addStretch()
        self.setWidget(container)
        self.show()

    def open_bed_input(self):
        window=New_Bed_Input()
        self.child_windows.append(window)
        window.show() 

    def open_bed_view(self):
        window=Bed_View_Search_Delete()
        self.child_windows.append(window)
        window.show()


    def open_report_build(self):
        window=Reports_Build()
        self.child_windows.append(window)
        window.show()

    def open_statistics_view(self):
        window=Statistics_View()
        self.child_windows.append(window)
        window.show()                   

############################################################################################################################################################################################################################################################################################################

class AdminDashboard(QScrollArea):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("background-color:white;")

        container = QWidget()
        container.setStyleSheet("background: #F8FAFC;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 32)
        layout.setSpacing(24)

        # Header
        layout.addWidget(SectionTitle("Admin Dashboard"))
        sub = QLabel("System overview & management")
        sub.setStyleSheet("color: #94A3B8; font-size: 13px;")
        layout.addWidget(sub)

        # Stat cards
        cards_row = QHBoxLayout()
        cards_row.setSpacing(16)
        for icon, title, value, color in [
            ("👥", "Total Users",    "124",  "#0369A1"),
            ("🏥", "Active Cases",   "38",   "#DC2626"),
            ("🩺", "Doctors",        "22",   "#16A34A"),
            ("💊", "Nurses",         "60",   "#D97706"),
        ]:
            cards_row.addWidget(StatCard(icon, title, value, color))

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
        
        