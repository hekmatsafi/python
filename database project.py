import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    father_name TEXT,
    department TEXT,
    semester INTEGER,
    phone TEXT
)
""")

conn.commit()


def add_student():
    name = input("Enter student name: ")
    father = input("Enter father name: ")
    department = input("Enter department: ")
    semester = int(input("Enter semester: "))
    phone = input("Enter phone: ")

    cursor.execute("""
    INSERT INTO students
    (name, father_name, department, semester, phone)
    VALUES (?, ?, ?, ?, ?)
    """, (name, father, department, semester, phone))

    conn.commit()
    print("Student added successfully!")


def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    for student in students:
        print(student)


def search_student():
    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print(student)
    else:
        print("Student not found!")


def update_student():
    student_id = int(input("Enter student ID: "))

    cursor.execute("""
    UPDATE students
    SET name = ?, father_name = ?,
        department = ?, semester = ?, phone = ?
    WHERE id = ?
    """, (
        input("New name: "),
        input("New father name: "),
        input("New department: "),
        int(input("New semester: ")),
        input("New phone: "),
        student_id
    ))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")


def delete_student():
    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Try again.")

conn.close()