import sys
import pandas as pd
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QPushButton,
    QMessageBox
)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Infineon IP Validation Tool")
        self.setGeometry(200, 200, 800, 500)

        layout = QVBoxLayout()

        self.title = QLabel("Infineon Semiconductor IP Validation Dashboard")
        layout.addWidget(self.title)

        self.button = QPushButton("Load Dataset")
        self.button.clicked.connect(self.load_data)
        layout.addWidget(self.button)

        self.status_label = QLabel("Dataset not loaded")
        layout.addWidget(self.status_label)

        self.setLayout(layout)

    def load_data(self):
        df = pd.read_csv("data/ip_test_data.csv")

        total = len(df)
        passed = len(df[df["Status"] == "Pass"])
        failed = len(df[df["Status"] == "Fail"])
        failure_rate = round((failed / total) * 100, 2)

        summary = (
            f"Dataset Loaded Successfully!\n"
            f"Total IPs Tested: {total}\n"
            f"Passed: {passed}\n"
            f"Failed: {failed}\n"
            f"Failure Rate: {failure_rate}%"
        )

        self.status_label.setText(summary)
app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec_())    