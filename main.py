import csv
import os
import tkinter as tk
from tkinter import ttk
from pathlib import Path


class IPValidationDashboard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("IP Validation Dashboard")
        self.geometry("760x480")
        self.minsize(720, 420)
        self.configure(bg="#f4f6f8")

        self.data_path = Path(__file__).resolve().parent / "data" / "ip_test_data.csv"
        self.create_widgets()
        self.load_data()

    def create_widgets(self):
        title = ttk.Label(
            self,
            text="IP Validation Dashboard",
            font=("Segoe UI", 20, "bold"),
        )
        title.pack(pady=(20, 10))

        subtitle = ttk.Label(
            self,
            text="Live summary of IP validation results",
            font=("Segoe UI", 10),
        )
        subtitle.pack(pady=(0, 20))

        summary_frame = ttk.Frame(self, padding=15)
        summary_frame.pack(fill="x", padx=20)

        self.status_label = ttk.Label(
            summary_frame,
            text="Loading data...",
            justify="left",
            font=("Segoe UI", 11),
        )
        self.status_label.pack(anchor="w")

        button_bar = ttk.Frame(self, padding=(20, 15))
        button_bar.pack(fill="x")

        ttk.Button(button_bar, text="Reload Data", command=self.load_data).pack(anchor="e")

        self.results_box = tk.Text(self, height=16, width=100, wrap="word")
        self.results_box.pack(padx=20, pady=(10, 20), fill="both", expand=True)
        self.results_box.configure(state="disabled")

    def load_data(self):
        if not self.data_path.exists():
            self.status_label.config(text=f"Data file not found: {self.data_path}")
            self.results_box.configure(state="normal")
            self.results_box.delete("1.0", tk.END)
            self.results_box.insert(tk.END, "Please generate the dataset first by running generate_dataset.py")
            self.results_box.configure(state="disabled")
            return

        with self.data_path.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))

        total = len(rows)
        passed = sum(1 for row in rows if row.get("Status", "").strip() == "Pass")
        failed = sum(1 for row in rows if row.get("Status", "").strip() == "Fail")
        failure_rate = round((failed / total) * 100, 2) if total else 0.0

        summary = (
            f"Dataset Loaded Successfully!\n"
            f"Total IPs Tested: {total}\n"
            f"Passed: {passed}\n"
            f"Failed: {failed}\n"
            f"Failure Rate: {failure_rate}%"
        )

        self.status_label.config(text=summary)

        self.results_box.configure(state="normal")
        self.results_box.delete("1.0", tk.END)
        for row in rows[:20]:
            self.results_box.insert(
                tk.END,
                f"{row.get('IP_Name', '-')} | Status: {row.get('Status', '-')} | "
                f"Voltage: {row.get('Voltage', '-')}V | Temp: {row.get('Temperature', '-')}C\n",
            )
        if len(rows) > 20:
            self.results_box.insert(tk.END, "\n... showing first 20 rows ...")
        self.results_box.configure(state="disabled")


if __name__ == "__main__":
    app = IPValidationDashboard()
    app.mainloop()