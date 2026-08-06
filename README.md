# Student Record Management API

A RESTful API built with **FastAPI**, **SQLAlchemy**, and **MySQL** for managing students, courses, and enrollments. This project demonstrates CRUD operations, database relationships, repository pattern, environment variable configuration, and proper error handling.



## Features

- Create, Read, Update, and Delete (CRUD) Students
- Create, Read, Update, and Delete (CRUD) Courses
- Enroll Students into Courses
- View all Enrollments
- View all Courses for a Student
- Prevent duplicate student emails
- Prevent duplicate course codes
- Prevent duplicate enrollments
- Proper HTTP status codes
- Error handling for invalid requests
- MySQL database with SQLAlchemy ORM
- Repository pattern for database operations


## Technologies Used

- Python 3
- FastAPI
- SQLAlchemy
- MySQL
- PyMySQL
- Pydantic
- Uvicorn
- python-dotenv



## Project Structure

t4g-cohort5-final-project/
│
├── app/
│   ├── models/
│   ├── repositories/
│   ├── routes/
│   ├── schemas/
│   ├── config.py
│   ├── database.py
│   └── main.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md


## Installation

Clone the repository
Go into the project folder
Create a virtual environment
Activate the virtual environment
Install dependencies
Create a `.env` file in the project root.

Example:

```env
DB_TYPE=mysql+pymysql
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=student_record_db
```

---

## Running the Project

Start the server

```bash
uvicorn app.main:app --reload
```

Open Swagger documentation

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Students

- POST `/students/`
- GET `/students/`
- GET `/students/{id}`
- PUT `/students/{id}`
- DELETE `/students/{id}`
- GET `/students/{id}/courses`

### Courses

- POST `/courses/`
- GET `/courses/`
- GET `/courses/{id}`
- PUT `/courses/{id}`
- DELETE `/courses/{id}`

### Enrollments

- POST `/enrollments/`
- GET `/enrollments/`

---

## Sample Student JSON

```json
{
  "first_name": "Edith",
  "last_name": "Oppong",
  "email": "edith@example.com",
  "age": 24
}
```

---

## Author

**Edith Oppong**

Tech4Girls Backend Development Cohort 5 Final Project