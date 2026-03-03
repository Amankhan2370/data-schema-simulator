PRAGMA foreign_keys = ON;

CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT NOT NULL
);

CREATE TABLE instructors (
    instructor_id INTEGER PRIMARY KEY,
    instructor_name TEXT NOT NULL,
    department_id INTEGER,
    years_experience INTEGER,
    FOREIGN KEY(department_id) REFERENCES departments(department_id)
);

CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    gender TEXT,
    study_level TEXT,
    enrollment_year INTEGER,
    age INTEGER
);

CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT NOT NULL,
    department_id INTEGER,
    credits INTEGER,
    difficulty_level TEXT,
    FOREIGN KEY(department_id) REFERENCES departments(department_id)
);

CREATE TABLE enrollments (
    student_id INTEGER,
    course_id INTEGER,
    instructor_id INTEGER,
    semester TEXT,
    grade REAL,
    attendance_rate REAL,
    PRIMARY KEY (student_id, course_id, semester),
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(course_id) REFERENCES courses(course_id),
    FOREIGN KEY(instructor_id) REFERENCES instructors(instructor_id)
);