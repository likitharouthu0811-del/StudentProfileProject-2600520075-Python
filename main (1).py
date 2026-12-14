
students = []
student_names = []

while True:
    print("\nEnter student details")
    student_id = input("Student ID: ")
    name = input("Student Name: ")
    age = int(input("Age: "))
    department = input("Department: ")
    year = int(input("Year of Study: "))

    student = {
        "Student ID": student_id,
        "Student Name": name,
        "Age": age,
        "Department": department,
        "Year of Study": year
    }

    students.append(student)
    student_names.append(name)

    print("\nStudent Profile")
    for detail, value in student.items():
        print(f"{detail}: {value}")

    if age >= 17:
        print("Admission eligibility: Eligible")
    else:
        print("Admission eligibility: Not eligible")

    again = input("\nAdd another student? (yes/no): ").strip().lower()
    if again != "yes":
        break

print("\nAll registered student names:")
for name in student_names:
    print(name)

print("Total students registered:", len(students))101