# Nama  : Zainul Majdi
# NIM   : F1D02310028
# Kelas : D Informatika 2023

import sys
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                            QLabel, QLineEdit, QPushButton, QComboBox, QFrame)
from PySide6.QtCore import Qt

class FormBiodataMahasiswa(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Form Biodata Mahasiswa")
        self.setFixedWidth(400)
        
        # Layout utama
        self.layout = QVBoxLayout()
        self.layout.setSpacing(10)

        # Input Nama Lengkap
        self.layout.addWidget(QLabel("Nama Lengkap:"))
        self.input_nama = QLineEdit()
        self.layout.addWidget(self.input_nama)

        # Input NIM
        self.layout.addWidget(QLabel("NIM:"))
        self.input_nim = QLineEdit()
        self.layout.addWidget(self.input_nim)

        # Input Kelas
        self.layout.addWidget(QLabel("Kelas:"))
        self.input_kelas = QLineEdit()
        self.layout.addWidget(self.input_kelas)

        # Input Jenis Kelamin (ComboBox)
        self.layout.addWidget(QLabel("Jenis Kelamin:"))
        self.combo_gender = QComboBox()
        self.combo_gender.addItems(["-- Pilih --", "Laki-laki", "Perempuan"])
        self.layout.addWidget(self.combo_gender)

        # Layout untuk Tombol (Horizontal)
        button_layout = QHBoxLayout()
        self.btn_tampilkan = QPushButton("Tampilkan")
        self.btn_tampilkan.setStyleSheet("background-color: #5DADE2; color: white; font-weight: bold;")
        self.btn_tampilkan.clicked.connect(self.tampilkan_data)
        
        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setStyleSheet("background-color: #ABB2B9; color: white; font-weight: bold;")
        self.btn_reset.clicked.connect(self.reset_form)
        
        button_layout.addWidget(self.btn_tampilkan)
        button_layout.addWidget(self.btn_reset)
        self.layout.addLayout(button_layout)

        # Area Hasil (Data Biodata)
        self.area_hasil = QFrame()
        self.area_hasil.setStyleSheet("background-color: #E8F6F3; border-left: 5px solid #27AE60; border-radius: 5px;")
        self.hasil_layout = QVBoxLayout(self.area_hasil)
        
        self.label_judul_hasil = QLabel("DATA BIODATA")
        self.label_judul_hasil.setStyleSheet("font-weight: bold; color: #145A32;")
        self.hasil_layout.addWidget(self.label_judul_hasil)
        
        self.label_output = QLabel("")
        self.hasil_layout.addWidget(self.label_output)
        
        self.layout.addWidget(self.area_hasil)
        self.label_output.setStyleSheet("font-size: 14px; color: #145A32;")
        self.area_hasil.hide() 

        self.setLayout(self.layout)

    def tampilkan_data(self):
        nama = self.input_nama.text()
        nim = self.input_nim.text()
        kelas = self.input_kelas.text()
        gender = self.combo_gender.currentText()

        # Validasi field kosong
        if not nama or not nim or not kelas or gender == "-- Pilih --":
            self.label_output.setText("<font color='red'>Harap isi semua data!</font>")
            self.area_hasil.show()
            return

        # Format teks hasil
        teks = (f"Nama: {nama}\n"
                f"NIM: {nim}\n"
                f"Kelas: {kelas}\n"
                f"Jenis Kelamin: {gender}")
        
        self.label_output.setText(teks)
        self.area_hasil.show()

    def reset_form(self):
        self.input_nama.clear()
        self.input_nim.clear()
        self.input_kelas.clear()
        self.combo_gender.setCurrentIndex(0)
        self.label_output.setText("")
        self.area_hasil.hide()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FormBiodataMahasiswa()
    window.show()
    sys.exit(app.exec())