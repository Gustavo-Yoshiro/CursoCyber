from PyQt6 import QtWidgets, uic
app = QtWidgets.QApplication([])
janela = uic.loadUi("exemploui.ui")
janela.show()
app.exec()