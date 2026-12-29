import sqlite3

# 1. Create a temporary database in memory
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# 2. Create a table with columns
cursor.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)")

# 3. Insert multiple student records safely
students_data = [("Aarav", 85), ("Divya", 92), ("Kiran", 74)]
cursor.executemany("INSERT INTO students (name, marks) VALUES (?, ?)", students_data)
conn.commit()

# 4. Filter and sort students who scored 80 or above
cursor.execute("SELECT name, marks FROM students WHERE marks >= 80 ORDER BY marks DESC")
top_students = cursor.fetchall()

print("Top Scorers (80+):")
for student in top_students:
    print(f"Name: {student[0]}, Marks: {student[1]}")

# 5. Close the database connection
conn.close()
