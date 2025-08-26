import csv
from datetime import datetime
import os

FILENAME = "attendance.csv"

def mark_attendance(employee_name):
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    file_exists = os.path.isfile(FILENAME)
    
    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Employee Name", "Date", "Time"])  # header
        writer.writerow([employee_name, date_str, time_str])
    print(f"Attendance marked for {employee_name} at {date_str} {time_str}")

def generate_report(employee_name):
    if not os.path.isfile(FILENAME):
        print("Attendance file not found.")
        return
    with open(FILENAME, mode='r', newline='') as file:
        reader = csv.DictReader(file)
        records = [row for row in reader if row["Employee Name"].lower() == employee_name.lower()]
    
    if not records:
        print(f"No attendance records found for {employee_name}.")
        return
    
    print(f"Attendance report for {employee_name}:")
    for record in records:
        print(f"Date: {record['Date']}, Time: {record['Time']}")

# Example usage
if __name__ == "__main__":
    while True:
        print("\nOptions: mark / report / exit")
        choice = input("Choose an option: ").strip().lower()
        if choice == "mark":
            name = input("Enter employee name: ").strip()
            mark_attendance(name)
        elif choice == "report":
            name = input("Enter employee name for report: ").strip()
            generate_report(name)
        elif choice == "exit":
            print("Exiting.")
            break
        else:
            print("Invalid option. Try again.")
