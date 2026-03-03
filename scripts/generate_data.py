import sqlite3
import random
from faker import Faker

fake = Faker()

conn = sqlite3.connect("data/database.db")
cursor = conn.cursor()

departments = [
    "Computer Science",
    "Mathematics",
    "Business",
    "Psychology",
    "Engineering"
]

for i, name in enumerate(departments, start=1):
    cursor.execute(
        "INSERT INTO departments VALUES (?, ?)",
        (i, name)
    )

for i in range(1, 31):
    cursor.execute(
        "INSERT INTO instructors VALUES (?, ?, ?, ?)",
        (
            i,
            fake.name(),
            random.randint(1, 5),
            random.randint(1, 25)
        )
    )

for i in range(1, 601):

    gender = random.choice(["Male", "Female", "Non-binary"])
    level = random.choice(["Undergraduate", "Masters", "PhD"])

    cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
        (
            i,
            gender,
            level,
            random.randint(2018, 2025),
            random.randint(18, 40)
        )
    )

courses = [
    "Machine Learning",
    "Database Systems",
    "Statistics",
    "Marketing Analytics",
    "Psychometrics",
    "Data Mining"
]

difficulty_levels = ["Easy", "Medium", "Hard"]

for i, course in enumerate(courses, start=1):

    cursor.execute(
        "INSERT INTO courses VALUES (?, ?, ?, ?, ?)",
        (
            i,
            course,
            random.randint(1, 5),
            random.randint(3, 6),
            random.choice(difficulty_levels)
        )
    )

for _ in range(1200):

    cursor.execute(
        "INSERT OR IGNORE INTO enrollments VALUES (?, ?, ?, ?, ?, ?)",
        (
            random.randint(1, 600),
            random.randint(1, 6),
            random.randint(1, 30),
            random.choice(["Fall", "Spring", "Summer"]),
            round(random.uniform(40, 100), 2),
            round(random.uniform(50, 100), 2)
        )
    )

conn.commit()
conn.close()

print("Database populated successfully.")
