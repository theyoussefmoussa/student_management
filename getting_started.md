# Getting Started

This guide explains how to set up and run the Student Tracker CLI locally.

## Prerequisites

Make sure you have the following installed:

- Python 3.10+
- PostgreSQL
- Git

## 1. Clone the Repository

```bash
git clone <repository-url>
cd student-tracker-cli
```

## 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Configure Environment Variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

On Windows:

```powershell
copy .env.example .env
```

Update the database credentials in `.env`:

```env
DB_NAME=student_management_test
DB_USER=student_app
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

## 5. Create the Database

Create the PostgreSQL database:

```bash
sudo -u postgres createdb student_management_test
```

## 6. Initialize the Database Schema

Run the schema file:

```bash
sudo -u postgres psql -d student_management_test -f schema.sql
```

Make sure the database credentials in `.env` match your PostgreSQL configuration.

## 7. Run the Application

Start the CLI:

```bash
python main.py
```

## 8. Run Tests

Run the test suite using pytest:

```bash
python -m pytest -v
```

## Troubleshooting

- **Database connection error:** Check that PostgreSQL is running and your `.env` credentials are correct.
- **Module not found:** Make sure you are running the application from the project root and have activated the virtual environment.
- **Missing dependencies:** Run `pip install -r requirements.txt` again.

