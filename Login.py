from PyQt5.QtWidgets import (
    QWidget, QPushButton, QLabel, QLineEdit,
    QComboBox, QVBoxLayout, QHBoxLayout,
    QGraphicsDropShadowEffect
)
from PyQt5.QtGui import QPixmap, QColor, QIcon
from PyQt5.QtCore import Qt

class Login(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Medical Emergency System")
        self.setStyleSheet("background-color:white;")
        self.setGeometry(100, 100, 2300, 1250)
        self.setFixedSize(2300,1250)
        self._setup_ui()
        self.show()

    def _setup_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── LEFT SIDE: Background Image ────────────────────────────────────
        self.left_panel = QLabel()
        self.left_panel.setFixedSize(900, 1000)
        self.left_panel.setScaledContents(True)

        image_path = "assets/picture1.png"
        pixmap = QPixmap(image_path)
        if pixmap.isNull():
            # Fallback gradient if image is not found
            self.left_panel.setStyleSheet("""
                background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                    stop:0 #0F172A, stop:0.5 #0C4A6E, stop:1 #0EA5E9);
            """)
            overlay = QLabel("🏥", self.left_panel)
            overlay.setAlignment(Qt.AlignCenter)
            overlay.setGeometry(0, 0, 600, 700)
            overlay.setStyleSheet("font-size: 120px; background: transparent;")
        else:
            self.left_panel.setPixmap(pixmap)

        root.addWidget(self.left_panel)

        # ── RIGHT SIDE: Login Form ─────────────────────────────────────────
        right_panel = QWidget()
        right_panel.setFixedSize(1200, 1250)
        right_panel.setStyleSheet("background-color: #FFFFFF;")

        form_layout = QVBoxLayout(right_panel)
        form_layout.setContentsMargins(70, 60, 70, 60)
        form_layout.setSpacing(0)
        form_layout.setAlignment(Qt.AlignTop)

        # System badge
        icon_label = QLabel("✚  Medical Emergency System")
        icon_label.setStyleSheet("""
            color: #0369A1;
            font-size: 60px;
            font-weight: bold;
            letter-spacing: 1.5px;
        """)
        form_layout.addWidget(icon_label)
        form_layout.addSpacing(32)

        # Heading
        heading = QLabel("Welcome back")
        heading.setStyleSheet("""
            color: #0F172A;
            font-size: 32px;
            font-weight: bold;
            
        """)
        form_layout.addWidget(heading)
        form_layout.addSpacing(6)

        sub = QLabel("Sign in to access the system")
        sub.setStyleSheet("color: #94A3B8; font-size: 14px;")
        form_layout.addWidget(sub)
        form_layout.addSpacing(36)

        # Role
        form_layout.addWidget(self._field_label("Role"))
        form_layout.addSpacing(6)
        self.role_combo = QComboBox()
        self.role_combo.addItems(["🔧👤  Admin", "💉👩‍⚕️ Nurse", "🩺👨‍⚕️ Doctor"])
        self.role_combo.setFixedHeight(48)
        self.role_combo.setStyleSheet("""
            QComboBox {
                background: #F8FAFC;
                border: 1.5px solid #E2E8F0;
                border-radius: 10px;
                font-weight: bold;
                color: #1E293B;
                font-size: 25px;
                padding: 0 14px;
            }
            QComboBox:hover { border-color: #0EA5E9; }
            QComboBox::drop-down { border: none; width: 32px; }
            QComboBox QAbstractItemView {
                background: white;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                selection-background-color: #E0F2FE;
                selection-color: #0369A1;
                font-size: 14px;
                padding: 4px;
            }
        """)
        form_layout.addWidget(self.role_combo)
        form_layout.addSpacing(20)

        # Username
        form_layout.addWidget(self._field_label("Username"))
        form_layout.addSpacing(6)
        self.username = self._input_field("Enter your username")
        form_layout.addWidget(self.username)
        form_layout.addSpacing(20)

        # Password
        form_layout.addWidget(self._field_label("Password"))
        form_layout.addSpacing(6)
        self.password = self._input_field("Enter your password", is_password=True)
        form_layout.addWidget(self.password)
        form_layout.addSpacing(50)

       

        # Login Button
        self.login_btn = QPushButton("Sign In")
        self.login_btn.setFixedHeight(50)
        self.login_btn.setCursor(Qt.PointingHandCursor)
        self.login_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                    stop:0 #0369A1, stop:1 #0EA5E9);
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 25px;
                font-weight: bold;
                letter-spacing: 0.5px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                    stop:0 #0284C7, stop:1 #38BDF8);
            }
            QPushButton:pressed {
                background: #0369A1;
            }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(14, 165, 233, 120))
        self.login_btn.setGraphicsEffect(shadow)
        form_layout.addWidget(self.login_btn)

        form_layout.addStretch()

        # Footer
        footer = QLabel("© 2025 Medical Emergency System. All rights reserved.")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color: #CBD5E1; font-size: 11px;")
        form_layout.addWidget(footer)

        root.addWidget(right_panel)


    # ── Helpers ────────────────────────────────────────────────────────────────

    def _field_label(self, text: str) -> QLabel:
        label = QLabel(text)
        label.setStyleSheet("""
            color: #475569;
            font-size: 20px;
            font-weight: bold;
            letter-spacing: 0.8px;
        """)
        return label

    def _input_field(self, placeholder: str, is_password: bool = False) -> QLineEdit:
        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        field.setFixedHeight(48)
        if is_password:
            field.setEchoMode(QLineEdit.Password)
        field.setStyleSheet("""
            QLineEdit {
                background: #F8FAFC;
                border: 1.5px solid #E2E8F0;
                border-radius: 10px;
                color: #1E293B;
                font-size: 25px;
                padding: 0 14px;
                font-weight: bold;
            }
            QLineEdit:focus {
                border-color: #0EA5E9;
                background: #F0F9FF;
            }
            QLineEdit:hover {
                border-color: #BAE6FD;
            }
        """)
        return field
    
 
    
        
       