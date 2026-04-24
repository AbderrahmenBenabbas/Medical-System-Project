from PyQt5.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton,
    QFrame, QSizePolicy, QGraphicsDropShadowEffect, QDialog, QFormLayout, QLineEdit, QMessageBox
)
from PyQt5.QtGui import QColor, QPainter, QPen, QPainterPath, QFont, QPixmap, QBrush
from PyQt5.QtCore import Qt, QRectF, QPoint


# ─────────────────────────────────────────────────────────────────────────────
#  Reusable card widget
# ─────────────────────────────────────────────────────────────────────────────

class StatCard(QFrame):
    def __init__(self, icon: str, title: str, value: str, color: str, parent=None):
        super().__init__(parent)
        self.setFixedSize(400, 150)
        self.setStyleSheet(f"""
            QFrame {{
                background: white;
                border-radius: 14px;
                border-left: 5px solid {color};
                border:3px solid black;
                
            }}
        """)
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(18)
        shadow.setOffset(0, 4)
        shadow.setColor(QColor(0, 0, 0, 30))
        self.setGraphicsEffect(shadow)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(4)

        top = QHBoxLayout()
        icon_lbl = QLabel(icon)
        icon_lbl.setStyleSheet(f"font-size: 25px; background: transparent;")
        top.addWidget(icon_lbl)
        top.addStretch()
        layout.addLayout(top)

        val_lbl = QLabel(value)
        val_lbl.setStyleSheet(f"font-size: 25px; font-weight: bold; color: {color}; background: transparent;")
        layout.addWidget(val_lbl)

        title_lbl = QLabel(title)
        title_lbl.setStyleSheet("font-size: 20px; font-weight: bold; color: black; background: transparent;")
        layout.addWidget(title_lbl)


class SectionTitle(QLabel):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setStyleSheet("""
            font-size: 50px;
            font-weight: bold;
            color: #0F172A;
            border:5px solid black;
            padding: 10 0px;
            border-radius: 25px; 
        """)


class TableRow(QFrame):
    def __init__(self, cells: list, header=False, parent=None):
        super().__init__(parent)
        bg = "#F1F5F9" if header else "white"
        self.setStyleSheet(f"background: {bg}; border-radius: 6px;")
        row = QHBoxLayout(self)
        row.setContentsMargins(12, 8, 12, 8)
        row.setSpacing(0)
        for cell in cells:
            lbl = QLabel(str(cell))
            lbl.setStyleSheet(
                f"font-size: 12px; font-weight: {'bold' if header else 'normal'};"
                f"color: {'#475569' if header else '#1E293B'}; background: transparent;"
            )
            lbl.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
            row.addWidget(lbl)


class ActionButton(QPushButton):
    def __init__(self, text, color="#0369A1", on_click=None, parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedSize(400, 90)
        self.setStyleSheet(f"""
            QPushButton {{
                background: {color};
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 25px;
                font-weight: bold;
                padding: 0 20px;
            }}
            QPushButton:hover {{ opacity: 0.85; background: {color}CC;}}
        """)

        if on_click:
            self.clicked.connect(on_click)


# ─────────────────────────────────────────────────────────────────────────────
#  Sidebar
# ─────────────────────────────────────────────────────────────────────────────

class SidebarButton(QPushButton):
    def __init__(self, icon, label, parent=None):
        super().__init__(f"  {icon}  {label}", parent)
        self.setCheckable(True)
        self.setFixedHeight(45)
        self.setCursor(Qt.PointingHandCursor)
        self._update_style(False)

    def _update_style(self, active: bool):
        if active:
            self.setStyleSheet("""
                QPushButton {
                    background: rgba(14,165,233,0.15);
                    color: #0EA5E9;
                    border: none;
                    border-radius: 8px;
                    font-size: 20px;
                    font-weight: bold;
                    text-align: left;
                    padding-left: 15px;
                }
            """)
        else:
            self.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    color: #94A3B8;
                    border: none;
                    border-radius: 8px;
                    font-size: 20px;
                    text-align: left;
                    padding-left: 15px;
                }
                QPushButton:hover {
                    background: rgba(255,255,255,0.05);
                    color: #CBD5E1;
                }
            """)

    def setActive(self, active: bool):
        self._update_style(active)


# --- THE DETAIL POPUP ---
#This Styling Class is for View/Search/Delete Window, Exactly for Edit/Delete Window
class DetailDialog(QDialog):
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
        self.btn_layout = QHBoxLayout()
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

        # Connect signals
        self.btn_delete.clicked.connect(self.confirm_delete)
        self.btn_edit.clicked.connect(self.enable_editing)
        self.btn_save.clicked.connect(self.save_changes) # Fixed: Re-enabled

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