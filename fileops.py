import csv
import os
filename = "students.csv"
if not os.path.exists(filename):
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Age", "Grade"])

def add_student():
    id = input("Enter student ID: ")
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    grade = input("Enter student grade: ")
    with open(filename, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([id, name, age, grade])
    print("Student added successfully!\n")
def display_students():
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        print("\nStudent Records:")
        for row in reader:
            print(row)
def search_student():
    search_id = input("Enter student ID to search: ")
    found = False
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == search_id:
                print("Student Found:", row)
                found = True
                break
    if not found:
        print("Student not found.\n")

def update_student():
    update_id = input("Enter student ID to update: ")
    updated = False
    rows = []
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        rows = list(reader)
    for row in rows:
        if row[0] == update_id:
            row[1] = input("Enter new name: ")
            row[2] = input("Enter new age: ")
            row[3] = input("Enter new grade: ")
            updated = True
            break
    if updated:
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print("Student record updated.\n")
    else:
        print("Student ID not found.\n")
def delete_student():
    delete_id = input("Enter student ID to delete: ")
    deleted = False
    rows = []
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        rows = list(reader)
    rows_new = [row for row in rows if row[0] != delete_id]
    if len(rows_new) != len(rows):
        deleted = True
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows_new)
    if deleted:
        print("Student deleted successfully.\n")
    else:
        print("Student ID not found.\n")
while True:
    print("\n--- Student Records Management ---")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    
    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")
