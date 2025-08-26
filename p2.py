import csv
import os

FILENAME = "students.csv"

def add_student(name, roll, marks):
    file_exists = os.path.isfile(FILENAME)
    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Roll", "Marks"])  # header
        writer.writerow([name, roll, marks])
    print(f"Added student: {name}, Roll: {roll}, Marks: {marks}")

def read_students():
    if not os.path.isfile(FILENAME):
        raise FileNotFoundError(f"{FILENAME} not found!")
    with open(FILENAME, mode='r', newline='') as file:
        reader = csv.DictReader(file)
        students = list(reader)
    return students

def calculate_average_and_topper():
    students = read_students()
    if not students:
        print("No student records found.")
        return
    total = 0
    topper = None
    highest_marks = -1
    for s in students:
        marks = float(s["Marks"])
        total += marks
        if marks > highest_marks:
            highest_marks = marks
            topper = s
    average = total / len(students)
    print(f"Average Marks: {average:.2f}")
    print(f"Topper: {topper['Name']} (Roll: {topper['Roll']}) with {topper['Marks']} marks")

# Example usage
if __name__ == "__main__":
    # Add new students
    add_student("Alice", "101", 85)
    add_student("Bob", "102", 92)
    
    # Read and display all students
    try:
        students = read_students()
        print("Student Records:")
        for s in students:
            print(s)
        calculate_average_and_topper()
    except FileNotFoundError as e:
        print(e)
