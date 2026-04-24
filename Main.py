import sys
from PyQt5.QtWidgets import QApplication, QStackedWidget, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt
from Structuring import SidebarButton
from Login import Login
from Admin import AdminDashboard, User_Management, General_Reports, Settings
from Doctor import DoctorDashboard, My_Patients, AI_Assistant, Prescriptions, Doctor_Profile
from Nurse import NurseDashboard, Patient_Management, Emergency, Assign_Beds, Nurse_Profile

# ─────────────────────────────────────────────────────────────────────────────
#  Main Window
# ─────────────────────────────────────────────────────────────────────────────
class MainWindow(QWidget):
    def __init__(self, role: str = "Admin"):
        super().__init__()
        self.role = role
        self.setWindowTitle("Medical Emergency System")
        self.setGeometry(100, 100, 2300, 1250)
        self.setFixedSize(2300,1250)
        self._setup_ui()

    def _setup_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── Sidebar ────────────────────────────────────────────────────────
        sidebar = QWidget()
        sidebar.setFixedWidth(400)
        sidebar.setStyleSheet("background: #0F172A;")

        sv = QVBoxLayout(sidebar)
        sv.setContentsMargins(16, 24, 16, 24)
        sv.setSpacing(6)

        # Logo
        logo = QLabel("✚  MES")
        logo.setStyleSheet("color: #0EA5E9; font-size: 50px; font-weight: bold;")
        sv.addWidget(logo)
        sv.addSpacing(8)

        # Role badge
        role_badge = QLabel(f"Logged in as  {self.role}")
        role_badge.setStyleSheet("""
            color: white;
            font-size: 20px;
            padding: 6px 10px;
            background: rgba(255,255,255,0.04);
            border-radius: 6px;
            border:1px solid white;
        """)
        sv.addWidget(role_badge)
        sv.addSpacing(16)

        # Nav label
        nav_lbl = QLabel("NAVIGATION")
        nav_lbl.setStyleSheet("color: white; font-size: 10px; letter-spacing: 1.5px; font-weight: bold;")
        sv.addWidget(nav_lbl)

        # Nav buttons (role-specific)
        self.nav_buttons = []
        nav_items = self._nav_items_for_role()
        for icon, label in nav_items:
            btn = SidebarButton(icon, label)
            btn.clicked.connect(lambda _, b=btn: self._on_nav(b))
            sv.addWidget(btn)
            self.nav_buttons.append(btn)

        sv.addStretch()

        # Logout
        logout_btn = QPushButton("🔴  Logout")
        logout_btn.setFixedHeight(40)
        logout_btn.setCursor(Qt.PointingHandCursor)
        logout_btn.setStyleSheet("""
            QPushButton {
                background: rgba(220,38,38,0.12);
                color: #F87171;
                border:1px solid white;
                border-radius: 8px;
                font-size: 20px;
                text-align: left;
                padding-left: 12px;
            }
            QPushButton:hover { background: rgba(220,38,38,0.22); }
        """)
        logout_btn.clicked.connect(self._logout)
        sv.addWidget(logout_btn)

        root.addWidget(sidebar)

        # ── Content area with QStackedWidget ──────────────────────────────
        self.stack = QStackedWidget()
        self.stack.setStyleSheet("background: #FFFFFF;")
        self._populate_stack()
        root.addWidget(self.stack)

        # Activate first nav button
        if self.nav_buttons:
            self.nav_buttons[0].setActive(True)

    # ── Nav items per role ─────────────────────────────────────────────────

    def _nav_items_for_role(self):
        if self.role == "Admin":
            return [
                ("🏠", "Dashboard"),
                ("👥", "User Management"),
                ("📋", "General and Reports"),
                ("⚙️", "Settings"),
            ]
        elif self.role == "Doctor":
            return [
                ("🏠", "Dashboard"),
                ("🧑👩", "Patients"),
                ("🤖", "AI Assistant"),
                ("📝", "Prescriptions"),
                ("🪪", "Profile")
            ]
        else:  # Nurse
            return [
                ("🏠", "Dashboard"),
                ("🧑👩", "Patients"),
                ("🚑", "Emergency"),
                ("🛏️", "Assign Beds"),
                ("🪪", "Profile")
            ]

    # ── Stack pages ────────────────────────────────────────────────────────

    def _populate_stack(self):
        if self.role == "Admin":
            self.stack.addWidget(AdminDashboard())      # 0 – Dashboard
            self.stack.addWidget(User_Management())     # 1 – User Management
            self.stack.addWidget(General_Reports())     # 2 – General and Reports
            self.stack.addWidget(Settings())            # 3 – Settings

        elif self.role == "Doctor":
            self.stack.addWidget(DoctorDashboard())     # 0 – Dashboard
            self.stack.addWidget(My_Patients())         # 1 – My Patients
            self.stack.addWidget(AI_Assistant())        # 2 – AI Assistant
            self.stack.addWidget(Prescriptions())       # 3 – Prescriptions
            self.stack.addWidget(Doctor_Profile())             # 4 – Profile

        else:  # Nurse
            self.stack.addWidget(NurseDashboard())      # 0 – Dashboard
            self.stack.addWidget(Patient_Management())  # 1 – Patient Management
            self.stack.addWidget(Emergency())           # 2 – Emergency
            self.stack.addWidget(Assign_Beds())         # 3 – Assign Beds
            self.stack.addWidget(Nurse_Profile())        # 4 – Profile

    # ── Handlers ───────────────────────────────────────────────────────────

    def _on_nav(self, clicked_btn: SidebarButton):
        for i, btn in enumerate(self.nav_buttons):
            btn.setActive(btn is clicked_btn)
            if btn is clicked_btn:
                self.stack.setCurrentIndex(i)

    def _logout(self):
        self.close()
        self.controller.login = Login()
        self.controller.login.login_btn.clicked.connect(self.controller.open_main)
        self.controller.login.show()

    def _reopen(self):
        role = self._login.role_combo.currentText().strip().split()[-1]
        self._login.close()
        w = MainWindow(role)
        w.show()
        self._next = w    

    def set_controller(self, controller):
        self.controller = controller    


class AppController:
    def __init__(self):
        self.login = Login()
        self.login.login_btn.clicked.connect(self.open_main)
        self.login.show()

    def open_main(self):
        role = self.login.role_combo.currentText().strip().split()[-1]
        self.login.close()

        self.main_window = MainWindow(role)   # ✅ STORED
        self.main_window.show()

        # Optional: allow logout to reopen login
        self.main_window.set_controller(self)



if __name__ == "__main__":
    app = QApplication(sys.argv)

    controller = AppController()   # ✅ ONE ROOT OBJECT

    sys.exit(app.exec_())