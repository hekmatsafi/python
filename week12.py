conn = sqlite3.connect("university.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    department TEXT,
    semester INTEGER
)
""")

students = [
    ("Ahmad", 20, "Computer Science", 2),
    ("Maryam", 21, "Economics", 4),
    ("Farid", 19, "Mathematics", 1),
    ("Laila", 22, "Physics", 6),
    ("Omar", 20, "Biology", 2)
]

cursor.executemany("""
INSERT INTO students (name, age, department, semester)
VALUES (?, ?, ?, ?)
""", students)

print("\nAll Students:")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

print("\nStudents in Semester 2:")
cursor.execute(
    "SELECT * FROM students WHERE semester = ?", (2,)
)
for row in cursor.fetchall():
    print(row)

cursor.execute("""
UPDATE students
SET department = ?
WHERE id = ?
""", ("Statistics", 3))

cursor.execute(
    "DELETE FROM students WHERE id = ?", (5,)
)


print("\nFinal Students Table:")
cursor.execute("SELECT * FROM students ORDER BY id")
for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()