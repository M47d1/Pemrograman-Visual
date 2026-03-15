# Nama  : Zainul Majdi
# NIM   : F1D02310028
# Kelas : D Informatika 2023

import sys
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                            QLabel, QLineEdit, QPushButton, QCheckBox, QFrame)
from PySide6.QtCore import Qt

class LoginForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.setFixedWidth(350)
        
        # Layout Utama
        layout = QVBoxLayout()
        layout.setSpacing(15)

        # Header "LOGIN"
        header = QLabel("LOGIN")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("""
            background-color: #9B59B6; 
            color: white; 
            font-size: 18px; 
            font-weight: bold; 
            padding: 15px;
            border-radius: 5px;
        """)
        layout.addWidget(header)

        # Input Username
        layout.addWidget(QLabel("Username:"))
        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Masukkan username")
        self.input_user.setStyleSheet("padding: 8px; border: 1px solid #27AE60; border-radius: 3px;")
        layout.addWidget(self.input_user)

        # Input Password
        layout.addWidget(QLabel("Password:"))
        self.input_pass = QLineEdit()
        self.input_pass.setPlaceholderText("Masukkan password")
        self.input_pass.setEchoMode(QLineEdit.EchoMode.Password) # Sembunyikan password
        self.input_pass.setStyleSheet("padding: 8px; border: 1px solid #27AE60; border-radius: 3px;")
        layout.addWidget(self.input_pass)

        # Checkbox Toggle Password
        self.check_show = QCheckBox("Tampilkan Password")
        self.check_show.stateChanged.connect(self.toggle_password)
        layout.addWidget(self.check_show)

        # Layout Tombol (Horizontal)
        btn_layout = QHBoxLayout()
        self.btn_login = QPushButton("Login")
        self.btn_login.setStyleSheet("background-color: #58D68D; color: white; font-weight: bold; padding: 10px;")
        self.btn_login.clicked.connect(self.cek_login)
        
        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setStyleSheet("background-color: #95A5A6; color: white; font-weight: bold; padding: 10px;")
        self.btn_reset.clicked.connect(self.reset_form)
        
        btn_layout.addWidget(self.btn_login)
        btn_layout.addWidget(self.btn_reset)
        layout.addLayout(btn_layout)

        # Area Pesan (Status Login)
        self.status_frame = QFrame()
        self.status_layout = QVBoxLayout(self.status_frame)
        self.label_status = QLabel("")
        self.status_layout.addWidget(self.label_status)
        layout.addWidget(self.status_frame)
        self.status_frame.hide() # Sembunyikan di awal

        self.setLayout(layout)

    def toggle_password(self, state):
        if state == Qt.Checked.value:
            self.input_pass.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.input_pass.setEchoMode(QLineEdit.EchoMode.Password)

    def cek_login(self):
        username = self.input_user.text()
        password = self.input_pass.text()

        if username == "admin" and password == "12345":
            self.label_status.setText("Login berhasil! Selamat datang, admin.")
            self.status_frame.setStyleSheet("""
                background-color: #D5F5E3; 
                border-left: 5px solid #27AE60; 
                padding: 10px;
                border-radius: 3px;
            """)
            self.label_status.setStyleSheet("color: #145A32;")
        else:
            self.label_status.setText("Login gagal! Username atau password salah.")
            self.status_frame.setStyleSheet("""
                background-color: #FADBD8; 
                border-left: 5px solid #CB4335; 
                padding: 10px;
                border-radius: 3px;
            """)
            self.label_status.setStyleSheet("color: #7B241C;")
        
        self.status_frame.show()

    def reset_form(self):
        self.input_user.clear()
        self.input_pass.clear()
        self.check_show.setChecked(False)
        self.status_frame.hide()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginForm()
    window.show()
    sys.exit(app.exec())