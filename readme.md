# Student Tracker CLI

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![psycopg](https://img.shields.io/badge/psycopg-3-336791)
![python-dotenv](https://img.shields.io/badge/python--dotenv-ECD53F?logo=dotenv&logoColor=black)

A command-line student management system built with Python and PostgreSQL.

**Status:** In development.

## Features

- Add a student
- View all students
- Search for a student by username
- Deactivate a student
- Remove a student
- Input validation for username, name, and level
- PostgreSQL database integration

## Project Structure

```text
.
├── database/
│   ├── __init__.py
│   └── connection.py
├── src/
│   ├── __init__.py
│   ├── constants.py
│   ├── student_operations.py
│   ├── student_repository.py
│   └── utils.py
├── tests/
├── .env.example
├── .gitignore
├── main.py
├── schema.sql
├── requirements.txt
├── README.md
└── GETTING_STARTED.md
```

## Architecture

The project separates user interaction from database operations:

- **main.py:** Application entry point and CLI menu.
- **student_operations.py:** Handles user interaction and student operations.
- **student_repository.py:** Handles database queries.
- **database/connection.py:** Manages PostgreSQL connections.
- **utils.py:** Contains reusable validation functions.

## Database

The application uses PostgreSQL with a `students` table.

| Column | Description |
|---|---|
| `username` | Unique student username (Primary Key) |
| `student_name` | Student's name |
| `student_level` | Student's academic level |
| `is_active` | Student's account status |

## Getting Started

For installation instructions, database configuration, and running the application, see **[GETTING_STARTED.md](GETTING_STARTED.md)**.

## Author

**Youssef Moussa**

Connect with me: [LinkedIn](https://linkedin.com/in/theyoussefmoussa)

Visit my [Portfolio](https://theyoussefmoussa.github.io).