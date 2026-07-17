import sys
from unittest import result
import pandas as pd
from automation.data_loader import load_dataset
from ai_agents.analyzer import analyze_ip_data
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

        self.load_button = QPushButton("Load Dataset")
        self.load_button.clicked.connect(self.load_data)
        layout.addWidget(self.load_button)

        self.ai_button = QPushButton("Show AI Insights")
        self.ai_button.clicked.connect(self.show_ai_insights)
        layout.addWidget(self.ai_button)

        self.report_button = QPushButton("Generate Report")
        self.report_button.clicked.connect(self.generate_report)
        layout.addWidget(self.report_button)

        self.status_label = QLabel("Dataset not loaded")
        layout.addWidget(self.status_label)

        self.dataset_result = None
        self.insights = []

        self.setLayout(layout)

    def load_data(self):
        self.dataset_result = load_dataset("data/ip_test_data.csv")
        self.insights = analyze_ip_data(self.dataset_result["dataframe"])

    def show_ai_insights(self):
        result = load_dataset("data/ip_test_data.csv")
        insights = analyze_ip_data(result["dataframe"])

        message = ""

        for item in insights:
            message += f".{item}\n"
        QMessageBox.information(self , "AI Engineering Assistant", message)

    def generate_report(self):
        print("Generating report clicked")
        
        summary = (
            f"Dataset Loaded Successfully!\n\n"
            f"Total IPs Tested: {self.dataset_result['total']}\n"
            f"Passed: {self.dataset_result['passed']}\n"
            f"Failed: {self.dataset_result['failed']}\n"
            f"Failure Rate: {self.dataset_result['failure_rate']}%\n\n"
            "Engineering Insights:\n"
        )

        for item in self.insights:
            summary += f"• {item}\n"

        self.status_label.setText(summary)
    
app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec_())    