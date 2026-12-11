# # import sys
# # from PyQt5.QtWidgets import (
# #     QApplication,
# #     QWidget,
# #     QGridLayout,
# #     QPushButton,
# #     QLabel,
# #     QVBoxLayout,
# # )


# # class MyApp(QWidget):
# #     def __init__(self):
# #         super().__init__()

# #         self.res = QLabel()
# #         self.res.setStyleSheet(
# #             "background-color: white;border-style: solid;border-width: 1px;"
# #         )
# #         self.res.setFixedSize(400, 30)

# #         self.btn_clear = QPushButton("C")
# #         self.btn_back = QPushButton("<")
# #         self.btn_percent = QPushButton("%")
# #         self.btn_divide = QPushButton("/")

# #         self.btn1 = QPushButton("1")
# #         self.btn2 = QPushButton("2")
# #         self.btn3 = QPushButton("3")
# #         self.btn_qoshish = QPushButton("+")

# #         self.btn4 = QPushButton("4")
# #         self.btn5 = QPushButton("5")
# #         self.btn6 = QPushButton("6")
# #         self.btn_ayrim = QPushButton("-")

# #         self.btn7 = QPushButton("7")
# #         self.btn8 = QPushButton("8")
# #         self.btn9 = QPushButton("9")
# #         self.btn_kopaytirish = QPushButton("*")

# #         self.btn_change = QPushButton("+/-")
# #         self.btn_zero = QPushButton("0")
# #         self.btn_point = QPushButton(".")
# #         self.btn_teng = QPushButton("=")

# #         grid = QGridLayout()

# #         grid.addWidget(self.btn_clear, 0, 0)
# #         grid.addWidget(self.btn_back, 0, 1)
# #         grid.addWidget(self.btn_percent, 0, 2)
# #         grid.addWidget(self.btn_divide, 0, 3)

# #         grid.addWidget(self.btn7, 1, 0)
# #         grid.addWidget(self.btn8, 1, 1)
# #         grid.addWidget(self.btn9, 1, 2)
# #         grid.addWidget(self.btn_kopaytirish, 1, 3)

# #         grid.addWidget(self.btn4, 2, 0)
# #         grid.addWidget(self.btn5, 2, 1)
# #         grid.addWidget(self.btn6, 2, 2)
# #         grid.addWidget(self.btn_ayrim, 2, 3)

# #         grid.addWidget(self.btn1, 3, 0)
# #         grid.addWidget(self.btn2, 3, 1)
# #         grid.addWidget(self.btn3, 3, 2)
# #         grid.addWidget(self.btn_qoshish, 3, 3)

# #         grid.addWidget(self.btn_change, 4, 0)
# #         grid.addWidget(self.btn_zero, 4, 1)
# #         grid.addWidget(self.btn_point, 4, 2)
# #         grid.addWidget(self.btn_teng, 4, 3)

# #         main_loyaut = QVBoxLayout()
# #         main_loyaut.addWidget(self.res)
# #         main_loyaut.addLayout(grid)

# #         self.setLayout(main_loyaut)
# #         self.btn1.clicked.connect(self.bir)
# #         self.btn2.clicked.connect(self.ikki)
# #         self.btn3.clicked.connect(self.uch)
# #         self.btn4.clicked.connect(self.tort)
# #         self.btn5.clicked.connect(self.besh)
# #         self.btn6.clicked.connect(self.olti)
# #         self.btn7.clicked.connect(self.yetti)
# #         self.btn8.clicked.connect(self.sakkiz)
# #         self.btn9.clicked.connect(self.toqqiz)
# #         self.btn_zero.clicked.connect(self.zero)
# #         self.btn_back.clicked.connect(self.back)

# #     def bir(self):
# #         old = self.res.text()
# #         old += "1"
# #         self.res.setText(old)

# #     def ikki(self):
# #         old = self.res.text()
# #         old += "2"
# #         self.res.setText(old)

# #     def uch(self):
# #         old = self.res.text()
# #         old += "3"
# #         self.res.setText(old)

# #     def tort(self):
# #         old = self.res.text()
# #         old += "4"
# #         self.res.setText(old)

# #     def besh(self):
# #         old = self.res.text()
# #         old += "5"
# #         self.res.setText(old)

# #     def olti(self):
# #         old = self.res.text()
# #         old += "6"
# #         self.res.setText(old)

# #     def yetti(self):
# #         old = self.res.text()
# #         old += "7"
# #         self.res.setText(old)

# #     def sakkiz(self):
# #         old = self.res.text()
# #         old += "8"
# #         self.res.setText(old)

# #     def toqqiz(self):
# #         old = self.res.text()
# #         old += "9"
# #         self.res.setText(old)

# #     def zero(self):
# #         old = self.res.text()
# #         old += "0"
# #         self.res.setText(old)

# #     def back(self):
# #         old = list(self.res.text())
# #         old.pop(-1)
# #         old = "".join(old)
# #         self.res.setText(old)

# # if __name__ == "__main__":
# #     app = QApplication(sys.argv)
# #     myApp = MyApp()
# #     myApp.show()
# #     sys.exit(app.exec_())

# # import sys
# # from PyQt5.QtWidgets import (
# #     QApplication,
# #     QWidget,
# #     QGridLayout,
# #     QPushButton,
# #     QLabel,
# #     QVBoxLayout,
# # )


# # class MyApp(QWidget):
# #     def __init__(self):
# #         super().__init__()

# #         self.res = QLabel()
# #         self.res.setStyleSheet(
# #             "background-color: white;border-style: solid;border-width: 1px;"
# #         )
# #         self.res.setFixedSize(400, 30)

# #         self.btn_clear = QPushButton("C")
# #         self.btn_back = QPushButton("<")
# #         self.btn_percent = QPushButton("%")
# #         self.btn_divide = QPushButton("/")

# #         self.btn1 = QPushButton("1")
# #         self.btn2 = QPushButton("2")
# #         self.btn3 = QPushButton("3")
# #         self.btn_qoshish = QPushButton("+")

# #         self.btn4 = QPushButton("4")
# #         self.btn5 = QPushButton("5")
# #         self.btn6 = QPushButton("6")
# #         self.btn_ayrim = QPushButton("-")

# #         self.btn7 = QPushButton("7")
# #         self.btn8 = QPushButton("8")
# #         self.btn9 = QPushButton("9")
# #         self.btn_kopaytirish = QPushButton("*")

# #         self.btn_change = QPushButton("+/-")
# #         self.btn_zero = QPushButton("0")
# #         self.btn_point = QPushButton(".")
# #         self.btn_teng = QPushButton("=")

# #         self.store = [None, None, None]
# #         grid = QGridLayout()

# #         grid.addWidget(self.btn_clear, 0, 0)
# #         grid.addWidget(self.btn_back, 0, 1)
# #         grid.addWidget(self.btn_percent, 0, 2)
# #         grid.addWidget(self.btn_divide, 0, 3)

# #         grid.addWidget(self.btn7, 1, 0)
# #         grid.addWidget(self.btn8, 1, 1)
# #         grid.addWidget(self.btn9, 1, 2)
# #         grid.addWidget(self.btn_kopaytirish, 1, 3)

# #         grid.addWidget(self.btn4, 2, 0)
# #         grid.addWidget(self.btn5, 2, 1)
# #         grid.addWidget(self.btn6, 2, 2)
# #         grid.addWidget(self.btn_ayrim, 2, 3)

# #         grid.addWidget(self.btn1, 3, 0)
# #         grid.addWidget(self.btn2, 3, 1)
# #         grid.addWidget(self.btn3, 3, 2)
# #         grid.addWidget(self.btn_qoshish, 3, 3)

# #         grid.addWidget(self.btn_change, 4, 0)
# #         grid.addWidget(self.btn_zero, 4, 1)
# #         grid.addWidget(self.btn_point, 4, 2)
# #         grid.addWidget(self.btn_teng, 4, 3)

# #         main_loyaut = QVBoxLayout()
# #         main_loyaut.addWidget(self.res)
# #         main_loyaut.addLayout(grid)

# #         self.setLayout(main_loyaut)
# #         self.btn1.clicked.connect(self.bir)
# #         self.btn2.clicked.connect(self.ikki)
# #         self.btn3.clicked.connect(self.uch)
# #         self.btn4.clicked.connect(self.tort)
# #         self.btn5.clicked.connect(self.besh)
# #         self.btn6.clicked.connect(self.olti)
# #         self.btn7.clicked.connect(self.yetti)
# #         self.btn8.clicked.connect(self.sakkiz)
# #         self.btn9.clicked.connect(self.toqqiz)
# #         self.btn_zero.clicked.connect(self.zero)
# #         self.btn_back.clicked.connect(self.back)
# #         self.btn_clear.clicked.connect(self.clear)
# #         self.btn_qoshish.clicked.connect(self.qoshish)
# #         self.btn_teng.clicked.connect(self.teng)
# #         self.btn_point.clicked.connect(self.nuqta)

# #     def nuqta(self):
# #         old = self.res.text()
# #         old += "."
# #         self.res.setText(old)

# #     def teng(self):
# #         old = self.res.text()
# #         self.store[2] = int(old)

# #         res = eval("".join([str(x) for x in self.store]))
# #         self.store = [res, None, None]
# #         self.res.setText(str(res))

# #     def qoshish(self):
# #         old = self.res.text()
# #         old += "+"
# #         self.store[0] = int(old[0 : len(old) - 1])
# #         self.store[1] = "+"
# #         # self.res.setText(old)

# #     def clear(self):
# #         self.res.setText("")

# #     def bir(self):
# #         if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
# #             self.store[2] = 0
# #             self.res.setText("")

# #         old = self.res.text()
# #         old += "1"
# #         self.res.setText(old)

# #     def ikki(self):
# #         if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
# #             self.store[2] = 0
# #             self.res.setText("")
# #         old = self.res.text()
# #         old += "2"
# #         self.res.setText(old)


# #     def uch(self):
# #         if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
# #             self.store[2] = 0
# #             self.res.setText("")
# #         old = self.res.text()
# #         old += "3"
# #         self.res.setText(old)

# #     def tort(self):
# #         if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
# #             self.store[2] = 0
# #             self.res.setText("")
# #         old = self.res.text()
# #         old += "4"
# #         self.res.setText(old)

# #     def besh(self):
# #         if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
# #             self.store[2] = 0
# #             self.res.setText("")
# #         old = self.res.text()
# #         old += "5"
# #         self.res.setText(old)

# #     def olti(self):
# #         if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
# #             self.store[2] = 0
# #             self.res.setText("")
# #         old = self.res.text()
# #         old += "6"
# #         self.res.setText(old)

# #     def yetti(self):
# #         if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
# #             self.store[2] = 0
# #             self.res.setText("")
# #         old = self.res.text()
# #         old += "7"
# #         self.res.setText(old)

# #     def sakkiz(self):
# #         if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
# #             self.store[2] = 0
# #             self.res.setText("")
# #         old = self.res.text()
# #         old += "8"
# #         self.res.setText(old)

# #     def toqqiz(self):
# #         if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
# #             self.store[2] = 0
# #             self.res.setText("")
# #         old = self.res.text()
# #         old += "9"
# #         self.res.setText(old)

# #     def zero(self):
# #         old = self.res.text()
# #         old += "0"
# #         self.res.setText(old)

# #     def back(self):
# #         old = list(self.res.text())
# #         old.pop(-1)
# #         old = "".join(old)
# #         self.res.setText(old)


# # if __name__ == "__main__":
# #     app = QApplication(sys.argv)
# #     myApp = MyApp()
# #     myApp.show()
# #     sys.exit(app.exec_())
# import sys
# from PyQt5.QtWidgets import (
#     QApplication, QWidget, QCheckBox, QVBoxLayout,
#     QHBoxLayout, QLabel, QPushButton
# )

# from PyQt5 import QtCore

# class MyApp(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("QCheckBox")
#         self.setMinimumSize(400, 200)
#         self.setStyleSheet("font-size:25px")
#         # --- Main Layout ---
#         self.layout = QVBoxLayout()
#         self.setLayout(self.layout)

#         # --- Label ---
#         self.lang_label = QLabel("Qaysi tillarni bilasiz?")
#         self.lang_label.setAlignment(QtCore.Qt.AlignCenter)
#         self.layout.addWidget(self.lang_label)

#         # --- Checkboxes ---
#         self.checkBoxA = QCheckBox("C")
#         self.checkBoxB = QCheckBox("C++")
#         self.checkBoxC = QCheckBox("Python")
#         self.checkBoxD = QCheckBox("JS")
#         self.checkBoxE = QCheckBox("Go")

#         # Hammasini listga yig'ib qo'yamiz
#         self.checkBoxes = [self.checkBoxA, self.checkBoxB, self.checkBoxC, self.checkBoxD, self.checkBoxE]

#         # Layoutga qo'shamiz
#         for checkBox in self.checkBoxes:
#             self.layout.addWidget(checkBox)

#         # --- Button ---
#         self.btn_send = QPushButton("Send")

#         self.h_box = QHBoxLayout()
#         self.h_box.addStretch()
#         self.h_box.addWidget(self.btn_send)
#         self.layout.addLayout(self.h_box)

#         # Signal
#         self.btn_send.clicked.connect(self.on_press)

#     def on_press(self):
#         """Tanlangan checkboxlarni terminalga chiqarish"""
#         for checkBox in self.checkBoxes:
#             if checkBox.isChecked():
#                 print(checkBox.text())


# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     myApp = MyApp()
#     myApp.show()
#     sys.exit(app.exec_())

# import sys
# from PyQt5.QtWidgets import (
#     QApplication,
#     QWidget,
#     QRadioButton,
#     QHBoxLayout,
#     QVBoxLayout,
#     QLabel
# )

# class Example(QWidget):
#     def __init__(self):
#         super().__init__()
#         # Oynani sozlash
#         self.setGeometry(400, 300, 350, 250)
#         self.setWindowTitle("QRadioButton")
#         self.init_ui()

#     def init_ui(self):
#         # Layoutlar
#         vbox = QVBoxLayout()
#         hbox = QHBoxLayout()

#         # Radio tugmalar
#         self.rb1 = QRadioButton("Kichik")
#         self.rb2 = QRadioButton("O'rta")
#         self.rb3 = QRadioButton("Katta")

#         # Event bog‘lash
#         self.rb1.toggled.connect(self.update_label)
#         self.rb2.toggled.connect(self.update_label)
#         self.rb3.toggled.connect(self.update_label)

#         # Label
#         self.label = QLabel('')

#         # Layoutga joylash
#         hbox.addWidget(self.rb1)
#         hbox.addWidget(self.rb2)
#         hbox.addWidget(self.rb3)

#         vbox.addLayout(hbox)
#         vbox.addWidget(self.label)

#         self.setLayout(vbox)

#         self.show()

#     def update_label(self):
#         rbtn = self.sender()
#         if rbtn.isChecked():
#             self.label.setText(rbtn.text())
#             print(rbtn.text())

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     ex = Example()
#     sys.exit(app.exec())


# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QComboBox, QPushButton, QLabel

# class Window(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Python")
#         self.setGeometry(100, 100, 600, 400)
#         self.setStyleSheet("font-size:25px")

#         self.init_ui()
#         self.show()

#     def init_ui(self):
#         # Layout
#         layout = QVBoxLayout()

#         # ComboBox
#         geek_list = ("Geek", "Geeky Geek", "Legend Geek", "Ultra Legend Geek")
#         self.combo_box = QComboBox()
#         self.combo_box.addItems(geek_list)

#         # Button
#         self.button = QPushButton("Show content")
#         self.button.clicked.connect(self.show_content)

#         # Label
#         self.label = QLabel()

#         # Add widgets to layout
#         layout.addWidget(self.combo_box)
#         layout.addWidget(self.label)
#         layout.addWidget(self.button)

#         self.setLayout(layout)

#     def show_content(self):
#         content = self.combo_box.currentText()
#         index = self.combo_box.currentIndex()
#         self.label.setText(f"Content: {index} {content}")

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = Window()
#     sys.exit(app.exec())

# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QComboBox, QVBoxLayout

# class Example(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setFixedSize(500,500)
#         self.setWindowTitle("QComboBox Example")
#         self.setStyleSheet("font-size:25px")

#         self.vbox = QVBoxLayout()

#         self.setLayout(self.vbox)
#         # Label
#         self.qlabel = QLabel("Select a fruit")
#         self.vbox.addWidget(self.qlabel)

#         # ComboBox
#         self.combo = QComboBox()

#         fricts = ["Apple", "Pear", "Lemon", "Banana","KIWI"]

#         self.combo.addItems(fricts)
#         self.vbox.addWidget(self.combo)

#         # Signal
#         self.combo.activated[str].connect(self.onChanged)

#         self.show()

#     def onChanged(self, text):
#         self.qlabel.setText(text)

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     ex = Example()
#     sys.exit(app.exec_())

# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QMessageBox

# class MyApp(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("QMessageBox Misollar")
#         self.setMinimumSize(300, 200)

#         layout = QVBoxLayout()

#         # 1) Information
#         info_btn = QPushButton("Information")
#         info_btn.clicked.connect(self.show_info)
#         layout.addWidget(info_btn)

#         # 2) Warning
#         warn_btn = QPushButton("Warning")
#         warn_btn.clicked.connect(self.show_warning)
#         layout.addWidget(warn_btn)

#         # 3) Critical
#         crit_btn = QPushButton("Critical")
#         crit_btn.clicked.connect(self.show_critical)
#         layout.addWidget(crit_btn)

#         # 4) Question
#         ques_btn = QPushButton("Question")
#         ques_btn.clicked.connect(self.ask_question)
#         layout.addWidget(ques_btn)

#         self.setLayout(layout)

#     def show_info(self):
#         QMessageBox.information(self, "Ma'lumot", "Bu Information xabari!")

#     def show_warning(self):
#         QMessageBox.warning(self, "Ogohlantirish", "Bu Warning xabari!")

#     def show_critical(self):
#         QMessageBox.critical(self, "Xatolik", "Bu Critical xabari!")

#     def ask_question(self):
#         javob = QMessageBox.question(
#             self,
#             "Savol",
#             "Haqiqatan ham davom etmoqchimisiz?",
#             QMessageBox.Yes | QMessageBox.No
#         )

#         if javob == QMessageBox.Yes:
#             QMessageBox.information(self, "OK", "Siz YES tanladingiz.")
#         else:
#             QMessageBox.information(self, "OK", "Siz NO tanladingiz.")

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = MyApp()
#     window.show()
#     sys.exit(app.exec_())

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QRadioButton, QHBoxLayout, QPushButton, QFormLayout, QComboBox, QSpinBox, QMessageBox

class Sorovnoma(QWidget):
    def __init__(self):
        super().__init__()

        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Sorovnoma')
        self.setStyleSheet("font-size:25px")
        self.ism_input = QLineEdit(self)
        self.sharif_input = QLineEdit(self)

        self.jins_radio_erkak = QRadioButton('Erkak', self)
        self.jins_radio_erkak.setChecked(True)
        self.jins_radio_ayol = QRadioButton('Ayol', self)

        self.hbox = QHBoxLayout()
        self.hbox.addWidget(self.jins_radio_erkak)
        self.hbox.addWidget(self.jins_radio_ayol)

        self.yoshi_spinbox = QSpinBox(self)
        self.yoshi_spinbox.setMinimum(10)  # Minimum yosh
        self.yoshi_spinbox.setMaximum(120)  # Maksimum yosh

        self.mamlakat_combobox = QComboBox(self)
        self.mamlakat_combobox.addItems(["O'zbekiston", 'Rossiya', 'AQSh',"Kanada"])

        self.saqlash_btn = QPushButton('Saqlash', self)
        self.saqlash_btn.clicked.connect(self.saqlash)

        layout = QFormLayout()
        layout.addRow('Ism:', self.ism_input)
        layout.addRow('Sharif:', self.sharif_input)
        layout.addRow('Jins:', self.hbox)
        # layout.addRow()
        layout.addRow('Yoshi:', self.yoshi_spinbox)
        layout.addRow('Mamlakat:', self.mamlakat_combobox)
        layout.addRow('', self.saqlash_btn)

        self.setLayout(layout)

    def saqlash(self):
        ism = self.ism_input.text()
        if not ism:
            QMessageBox.information(self, "Ism", "Iltimos, Ismingizni kiriting!")
        sharif = self.sharif_input.text()
        if not sharif:
            QMessageBox.information(self, "Sharif", "Iltimos, Sharifingizni kiriting!")
        jins = 'Erkak' if self.jins_radio_erkak.isChecked() else 'Ayol'
        yoshi = self.yoshi_spinbox.value() 
        mamlakat = self.mamlakat_combobox.currentText()
        fayl_nomi = f"{sharif}.txt"
        if sharif:
            with open(fayl_nomi, 'w') as file:
                file.write(f'Ism: {ism}\nSharif: {sharif}\nJins: {jins}\nYoshi: {yoshi}\nMamlakat: {mamlakat}')

app = QApplication(sys.argv)
oyna = Sorovnoma()
oyna.show()
sys.exit(app.exec_())
