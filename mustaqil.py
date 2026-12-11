from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QFormLayout,
    QComboBox,
    QRadioButton,
    QSpinBox,
    QPushButton,
    QVBoxLayout,
    QLabel,
    QLineEdit
)
import sys

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("Sorovnoma")
window.resize(450, 350)

main_layout = QFormLayout()
ism = QLineEdit()
sharif = QLineEdit()
phone = QLineEdit()
fakultet = QLineEdit()

jins = QVBoxLayout()

erkak = QRadioButton("Erkak")
ayol = QRadioButton("Ayol")

jins.addWidget(erkak)
jins.addWidget(ayol)

yosh = QSpinBox()
yosh.setRange(1, 100)
yosh.setValue(18)

manzil = QComboBox()
manzil.addItems(
    [
        "Andijon viloyati",
        "Buxoro viloyati",
        "Farg'ona viloyati",
        "Jizzax viloyati",
        "Xorazm viloyati",
        "Namangan viloyati",
        "Navoiy viloyati",
        "Qashqadaryo viloyati",
        "Samarqand viloyati",
        "Sirdaryo viloyati",
        "Surxondaryo viloyati",
        "Toshkent viloyati",
        "Qoraqalpog'iston Respublikasi",
        "Toshkent shahri",
    ]
)

kurs = QComboBox()

kurs.addItems(["1", "2", "3", "4", "5", "6", "7"])

btn = QPushButton("Ma'lumotlarni Faylga Yozish")

main_layout.addRow("Ism: ", ism)
main_layout.addRow("Sharif: ", sharif)
main_layout.addRow("Yoshi: ", yosh)
main_layout.addRow("Jinsi: ", jins)
main_layout.addRow("Manzili: ", manzil)
main_layout.addRow("Telefon raqami: ", phone)
main_layout.addRow("Fakulteti: ", fakultet)
main_layout.addRow("Kurs: ", kurs)
main_layout.addRow("", btn)

window.setLayout(main_layout)

window.show()
sys.exit(app.exec_())
