
import sqlite3
import csv

DATABASE = "company.db"
REPORT = "schema_report.csv"


def create_sample_database():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT,
            salary REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY,
            project_name TEXT NOT NULL,
            budget REAL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM employees")

    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO employees VALUES (?, ?, ?, ?)",
            [
                (1, "Rahul", "IT", 45000),
                (2, "Priya", "HR", 38000),
                (3, "Amit", "IT", 52000)
            ]
        )

    cursor.execute("SELECT COUNT(*) FROM projects")

    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO projects VALUES (?, ?, ?)",
            [
                (1, "Website Development", 150000),
                (2, "Mobile Application", 200000)
            ]
        )

    connection.commit()
    connection.close()


def inspect_database():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()
    report = []

    for (table_name,) in tables:
        cursor.execute(f'PRAGMA table_info("{table_name}")')
        columns = cursor.fetchall()

        cursor.execute(f'SELECT COUNT(*) FROM "{table_name}"')
        row_count = cursor.fetchone()[0]

        for column in columns:
            report.append([
                table_name,
                column[1],
                column[2],
                "YES" if column[3] else "NO",
                row_count
            ])

    connection.close()

    with open(REPORT, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Table", "Column", "Data Type",
            "Not Null", "Table Row Count"
        ])
        writer.writerows(report)

    print("\nDATABASE SCHEMA REPORT")
    print("-" * 50)

    for item in report:
        print(
            f"Table: {item[0]} | Column: {item[1]} | "
            f"Type: {item[2]} | Rows: {item[4]}"
        )

    print(f"\nReport saved successfully: {REPORT}")


create_sample_database()
inspect_database()
