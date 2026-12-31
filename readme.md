# Student Tracker CLI

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![psycopg](https://img.shields.io/badge/psycopg-3-336791)
![python-dotenv](https://img.shields.io/badge/python--dotenv-ECD53F?logo=dotenv&logoColor=black)

A command-line student tracker built with Python and PostgreSQL.

**Status:** In development. Adding and deactivating students is implemented.

## Features

- Add a student
- Deactivate a student
- Input validation for username, name and level

## Project Structure

```
.
├── database/
│   ├── __init__.py
│   ├── connection.py          # Database connection
│   └── schema.sql             # Table definition
├── src/
│   ├── constants.py           # Shared constants
│   ├── student_operations.py  # Add and deactivate students
│   └── utils.py               # Helper functions
├── tests/
│   └── test_validators.py     # Validator tests
├── .env.example
├── .gitignore
├── main.py                    # Entry point
├── readme.md
└── requirements.txt
```

## Database

One table, `student`, holds the basic information: `username`, `name`, `level` and `is_active`.

## Getting Started

**Prerequisites:** Python 3.10+ and a running PostgreSQL server.

1. Create a virtual environment and install the dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill in your values:

   ```env
   host=localhost
   port=5432
   dbname=student_tracker
   user=postgres
   password=
   ```

3. Create the database and load the schema, using the same values as in `.env`:

   ```bash
   createdb -h localhost -p 5432 -U postgres student_tracker
   psql -h localhost -p 5432 -U postgres -d student_tracker -f database/schema.sql
   ```

## Running Tests

```bash
pip install pytest
python -m pytest
```

## Author

**Youssef Moussa**

Connect with me: [![LinkedIn](https://img.shields.io/badge/LinkedIn-theyoussefmoussa-0A66C2?style=flat)](https://linkedin.com/in/theyoussefmoussa)

Visit my portfolio: [![Portfolio](https://img.shields.io/badge/Portfolio-theyoussefmoussa.github.io-222222?style=flat&logo=githubpages&logoColor=white)](https://theyoussefmoussa.github.io)