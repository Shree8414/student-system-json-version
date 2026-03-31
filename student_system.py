import json

# Load data from file
def load_data():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except:
        return {}

# Save data to file
def save_data(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

def student_system():
    students = load_data()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Marks")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Show Topper")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            if name in students:
                print("Student already exists ❌")
            else:
                try:
                    marks = int(input("Enter marks: "))
                    students[name] = marks
                    save_data(students)
                    print("Student added ✅")
                except:
                    print("Invalid input ❌")

        elif choice == "2":
            print(students if students else "No data ❌")

        elif choice == "3":
            name = input("Enter name: ")
            if name in students:
                students[name] = int(input("Enter new marks: "))
                save_data(students)
                print("Updated ✅")
            else:
                print("Not found ❌")

        elif choice == "4":
            name = input("Enter name: ")
            if name in students:
                del students[name]
                save_data(students)
                print("Deleted ✅")
            else:
                print("Not found ❌")

        elif choice == "5":
            name = input("Enter name: ")
            print(students.get(name, "Not found ❌"))

        elif choice == "6":
            if students:
                topper = max(students, key=students.get)
                print("Topper:", topper, students[topper])
            else:
                print("No data ❌")

        elif choice == "7":
            break

        else:
            print("Invalid choice ❌")

student_system()