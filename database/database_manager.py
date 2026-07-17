import sqlite3
import pandas as pd

DATABASE_NAME = "ip_validation.db"

def create_database():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ip_validation(

        IP_Name TEXT,
        Temperature REAL,
        Voltage REAL,
        Power REAL,
        Status TEXT

    )
    """)

    connection.commit()

    print("Database and Table Created Successfully!")

    connection.close()

if __name__ == "__main__":
    create_database()


def import_csv_to_database():
    df = pd.read_csv("data/ip_test_data.csv")
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    for index, row in df.iterrows():
        cursor.execute("""
                       INSERT INTO ip_validation Values(?,?,?,?,?)
                       """, (
                           row["IP_Name"],
                           row["Temperature"],
                           row["Voltage"],
                           row["Power"],
                           row["Status"]
                       ))

    connection.commit()
    connection.close()

    print("Data imported successfully!")