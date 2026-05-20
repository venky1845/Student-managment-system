# Student Management System

Flask + MySQL REST API with a JS frontend.

---

## Project Structure

```
student-management/
├── app.py        # Flask backend (API routes)
├── static/
│   ├── index.html
│   ├── index.js
│   └── style.css
└── README.md
```

> Put `index.html`, `index.js`, and `style.css` inside a `static/` folder next to `app.py`.

---

## Database Setup

Run these in your MySQL shell before starting the app.

```sql
CREATE DATABASE IF NOT EXISTS student_management;

USE student_management;

CREATE TABLE students (
            id          INT AUTO_INCREMENT PRIMARY KEY,
            full_name   VARCHAR(100)  NOT NULL,
            email       VARCHAR(100)  NOT NULL UNIQUE,
            phone       VARCHAR(15)   NOT NULL,
            course      VARCHAR(50)   NOT NULL,
            enrolled_on DATE          NOT NULL DEFAULT (CURRENT_DATE)
       );
```

---

## Configuration

Open `app.py` and update the `DB_CONFIG` block at the top:

```python
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",
    "password": "your_password_here",
    "database": "student_management",
}
```

---

## Installation

```bash
pip install flask flask-cors mysql-connector-python
```

---

## Running the App

```bash
python app.py
```

On startup the app tests the MySQL connection. You will see either:

```
✅  MySQL connection OK
 * Running on http://127.0.0.1:5000
```

or an error telling you exactly what is wrong with the connection before the server starts.

Open `http://127.0.0.1:5000` in your browser to use the dashboard.

---

## API Endpoints

| Method | URL                       | Description              |
| ------ | ------------------------- | ------------------------ |
| GET    | `/api/students`           | List all students        |
| POST   | `/api/students`           | Add a new student        |
| GET    | `/api/students/<id>`      | Get one student          |
| PUT    | `/api/students/<id>`      | Update a student         |
| DELETE | `/api/students/<id>`      | Delete a student         |
| GET    | `/api/students/search?q=` | Search by name or course |

### POST / PUT request body

```json
{
  "full_name": "Alice Kumar",
  "email": "alice@example.com",
  "phone": "9876543210",
  "course": "Computer Science"
}
```

---

## Testing All Five Endpoints with curl

```bash
# 1. GET all students
curl http://127.0.0.1:5000/api/students

# 2. POST — add a student
curl -X POST http://127.0.0.1:5000/api/students \
     -H "Content-Type: application/json" \
     -d '{"full_name":"Alice Kumar","email":"alice@example.com","phone":"9876543210","course":"Computer Science"}'

# 3. PUT — update student with id 1
curl -X PUT http://127.0.0.1:5000/api/students/1 \
     -H "Content-Type: application/json" \
     -d '{"full_name":"Alice K.","email":"alice@example.com","phone":"9876543210","course":"Data Science"}'

# 4. DELETE — delete student with id 1
curl -X DELETE http://127.0.0.1:5000/api/students/1

# 5. SEARCH — search by name or course
curl "http://127.0.0.1:5000/api/students/search?q=Computer"
```
