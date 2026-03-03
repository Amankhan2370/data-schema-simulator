# SQLite University Enrollment Database

## Project Overview

This project demonstrates the design and implementation of a relational database using SQLite. The system models a simplified university course enrollment environment containing relationships between students, courses, instructors, and academic departments.

The database was created using SQLite and populated with synthetically generated data using Python. All records were generated programmatically and no external datasets were downloaded.

The project demonstrates the following database concepts:

* Relational database design
* Multiple normalized tables
* Foreign key constraints
* Compound primary keys
* Randomized synthetic data generation
* Reproducible database construction

The dataset contains more than **1000 records** and includes attributes representing nominal, ordinal, interval, and ratio measurement scales.

---

## Python Environment

This project was developed using:

Python version:

Python 3.13

A virtual environment named **venv** is used to isolate project dependencies.

---

## Setting Up the Virtual Environment

Create the virtual environment:

python3 -m venv venv

Activate the environment:

### macOS / Linux

source venv/bin/activate

### Windows

venv\Scripts\activate

After activation, your terminal prompt should display:

(venv)

---

## Installing Required Packages

Install the required dependency:

pip install faker

The Faker library is used to generate randomized but realistic names for instructors.

---

## Project Structure

sql_assignment

data/

* database.db

schema/

* schema.sql

scripts/

* generate_data.py

notebooks/

* exploration.ipynb

report/

* report.pdf

README.md

---

## Database Schema

The database contains five related tables.

### Departments

Stores academic department information.

* department_id (Primary Key)
* department_name

### Instructors

Stores instructor details and departmental affiliation.

* instructor_id (Primary Key)
* instructor_name
* department_id (Foreign Key)
* years_experience

### Students

Stores student demographic and academic information.

* student_id (Primary Key)
* gender
* study_level
* enrollment_year
* age

### Courses

Stores course details.

* course_id (Primary Key)
* course_name
* department_id (Foreign Key)
* credits
* difficulty_level

### Enrollments

Represents student participation in courses.

* student_id
* course_id
* instructor_id
* semester
* grade
* attendance_rate

The enrollments table uses a **compound primary key**:

(student_id, course_id, semester)

This prevents duplicate enrollments for the same student, course, and semester.

Foreign key constraints maintain relational integrity between tables.

---

## Measurement Types in the Dataset

The database contains attributes representing different measurement scales.

Nominal variables

* gender
* department_name

Ordinal variables

* difficulty_level (Easy < Medium < Hard)
* study_level (Undergraduate < Masters < PhD)

Interval variables

* enrollment_year

Ratio variables

* age
* credits
* years_experience
* grade
* attendance_rate

These variable types allow the database to support a wide range of analytical queries.

---

## Creating the Database

Run the following command to create the database schema.

sqlite3 data/database.db < schema/schema.sql

This initializes all tables and relationships.

---

## Generating the Dataset

After the schema has been created, run the data generation script:

python scripts/generate_data.py

This script inserts randomized records into the database while respecting relational constraints.

The enrollment table contains **more than 1000 rows**, satisfying the assignment requirement.

---

## Example SQL Query

Example query retrieving enrollment information across multiple tables:

SELECT
s.student_id,
c.course_name,
i.instructor_name,
e.semester

FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
JOIN instructors i ON e.instructor_id = i.instructor_id
LIMIT 10;

This demonstrates how relational joins allow information to be retrieved across multiple related tables.

---

## Reproducibility

The database can be fully regenerated using the following steps:

1. Create the schema
2. Activate the Python virtual environment
3. Install dependencies
4. Run the data generation script

Because the data is synthetically generated, the database can be recreated without relying on external data sources.

---

## Ethical and Data Privacy Considerations

All records in the database are artificially generated and do not represent real individuals.

Student records use anonymous identifiers rather than names or personal information. Instructor names are randomly generated using the Faker library.

Using synthetic data ensures that no personal or sensitive information is exposed and eliminates privacy risks. This approach is commonly used in academic and research environments when real datasets cannot be shared due to privacy regulations.

---

## Author

Postgraduate SQL Database Assignment
University Coursework Submission
