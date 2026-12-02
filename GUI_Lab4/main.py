import sys
from pathlib import Path

from PyQt5.QtCore import QObject, QTimer, QUrl, pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import QApplication
from PyQt5.QtQml import QQmlApplicationEngine


BASE_DIR = Path(__file__).resolve().parent
SAVE_DIR = BASE_DIR / "autosaves"
SAVE_FILE = SAVE_DIR / "canvas_autosave.png"
SAVE_INTERVAL_MS = 10_000


class Interface(QObject):
   
    saveRequested = pyqtSignal(str, arguments=["filePath"])

    def __init__(self):
        super().__init__()
        SAVE_DIR.mkdir(parents=True, exist_ok=True)

        self.timer = QTimer(self)
        self.timer.setInterval(SAVE_INTERVAL_MS)
        self.timer.timeout.connect(self.save_canvas)

    def start_autosave(self):
        
        self.timer.start()
        print(f"Автосохранение включено: каждые {SAVE_INTERVAL_MS // 1000} секунд")
        print(f"Папка сохранения: {SAVE_DIR}")

    @pyqtSlot()
    @pyqtSlot()
    def save_canvas(self):
         self.saveRequested.emit(str(SAVE_FILE))

    @pyqtSlot(bool, str)
    def save_result(self, success, file_path):
        if success:
            print(r"Автосохранение обновлено: GUI_Lab4\autosaves\canvas_autosave.png")
        else:
            print("Ошибка автосохранения!")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    interface = Interface()
    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("_backend", interface)

   
    engine.load(QUrl.fromLocalFile(str(BASE_DIR / "mainWindow.qml")))

    if not engine.rootObjects():
        print("Ошибка: не удалось загрузить mainWindow.qml")
        sys.exit(1)

    interface.start_autosave()
    sys.exit(app.exec_())
