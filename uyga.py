from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QFormLayout,
    QLineEdit,
    QPushButton,
    QComboBox,
    QLabel,
)
import sys
import json


class Valyuta_conver(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Valyuta Konvertatsiya dasturi")

        asosiy_layout = QFormLayout()

        line_edit = QLineEdit()
        asosiy_layout.addRow("So'm miqdorini kiriting: ", line_edit)
        valyuta_comboBox = QComboBox()
        valyuta_comboBox.addItems(
            ["USD", "EUR", "RUB", "GBP", "JPY", "AZN", "BDT", "BGN", "BHD", "BND"]
        )

        asosiy_layout.addRow("Valyutani tanlang: ", valyuta_comboBox)

        btn = QPushButton("O'gir")

        asosiy_layout.addRow("", btn)

        natija = QLabel()
        asosiy_layout.addRow("Natija: ", natija)

        def convert():
            with open("valyuta.json", "r") as file:
                currency = json.load(file)
            kurs_type = valyuta_comboBox.currentText()
            summa = float(line_edit.text())
            natija.setText(
                f"{summa} so'm = {round(summa/currency[kurs_type],2)} {kurs_type}"
            )

        btn.clicked.connect(convert)
        self.setLayout(asosiy_layout)


app = QApplication(sys.argv)
window = Valyuta_conver()
window.resize(430, 300)

window.show()
sys.exit(app.exec_())

