



from PyQt5.QtWidgets import (QApplication,QWidget,QLabel,QLineEdit,QVBoxLayout,QComboBox,QPushButton,QMessageBox)
import json

FILE = "loyiha.json"

class Exam(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("font-size: 30px")
        self.v_main_lay = QVBoxLayout()

        self.kitoblar= QLabel("KITOBLAR ROYXATI")
        self.lbl_nomi=QLabel("Kitob nomi:")
        self.edit_nomi=QLineEdit()
        self.edit_nomi.setPlaceholderText("Kitob nomini kiriting...")
        self.lbl_muallifi=QLabel("Muallif:")
        self.edit_muallifi=QLineEdit()
        self.edit_muallifi.setPlaceholderText("Muallif ismini kiriting...")
        self.lbl_narxi=QLabel("Narxi:")
        self.edit_narxi=QLineEdit()
        self.edit_narxi.setPlaceholderText("Kitob narxini kiriting...")
        self.badiiy=QComboBox()
        self.badiiy.addItem("Badiiy")
        self.badiiy.addItem("Drama")
        self.badiiy.addItem("Sarguzasht")
        self.badiiy.addItem("Lirk")
        self.saqlash=QPushButton("SAQLASH")
        self.saqlash.clicked.connect(self.saqlash_json)

        self.v_main_lay.addWidget(self.kitoblar)
        self.v_main_lay.addWidget(self.lbl_nomi)
        self.v_main_lay.addWidget(self.edit_nomi)
        self.v_main_lay.addWidget(self.lbl_muallifi)
        self.v_main_lay.addWidget(self.edit_muallifi)
        self.v_main_lay.addWidget(self.lbl_narxi)
        self.v_main_lay.addWidget(self.edit_narxi)
        self.v_main_lay.addWidget(self.badiiy)
        self.v_main_lay.addWidget(self.saqlash)
        self.setLayout(self.v_main_lay)

    def oqish(self):
        try:
            with open(FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def saqlash_json(self):
        nomi = self.edit_nomi.text().strip()
        muallif = self.edit_muallifi.text().strip()
        narxi = self.edit_narxi.text().strip()

        if not nomi or not muallif or not narxi:
            QMessageBox.warning(self, "Barcha maydonlarni to'ldiring!")
            return

        kitob = {
            "nomi": nomi,
            "muallif": muallif,
            "narxi": narxi,
            "turi": self.badiiy.currentText()
        }

        royxat = self.oqish()
        royxat.append(kitob)

        try:
            with open(FILE, "w", encoding="utf-8") as f:
                json.dump(royxat, f, ensure_ascii=False, indent=4)
            QMessageBox.information(self, "OK", "Saqlandi!")
            self.edit_nomi.clear()
            self.edit_muallifi.clear()
            self.edit_narxi.clear()
        except Exception as e:
            QMessageBox.critical(self, "Xato", str(e))

app = QApplication([])
w = Exam()
w.show()
app.exec_()
