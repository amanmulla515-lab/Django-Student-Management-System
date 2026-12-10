# Student Management System

## Project Overview

The **Student Management System** is a web-based application developed using Python, Django, PostgreSQL, HTML and CSS.

The main objective of this project is to manage student information, courses, enrollments, marks and attendance efficiently through a user-friendly web interface.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** PostgreSQL
- **Database Connectivity:** Psycopg
- **Environment Management:** Python Virtual Environment

## Features

### 1. Student Management
- Add new student records.
- View all registered students.
- View individual student details.
- Update student information.
- Delete student records.
- Search students by name or roll number.

### 2. Course Management
- Create and manage courses.
- Store course code, title, duration and fees.

### 3. Enrollment Management
- Enroll students into courses.
- Maintain admission dates.
- Prevent duplicate course enrollment.

### 4. Marks Management
- Record subject-wise student marks.
- Store maximum marks and obtained marks.

### 5. Attendance Management
- Record student attendance.
- Maintain attendance status (Present, Absent and Leave).

## Project Structure

```text
StudentProject/
│
├── StudentProject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── myapp/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── tests.py
│
├── templates/
│   └── myapp/
│       ├── base.html
│       ├── student_list.html
│       ├── student_form.html
│       ├── student_detail.html
│       └── student_confirm_delete.html
│
├── static/
│   └── css/
│       └── style.css
│
├── .env
├── .gitignore
├── manage.py
└── requirements.txt
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Student-Management-System.git
```

### Step 2: Navigate to Project Folder

```bash
cd StudentProject
```

### Step 3: Create Virtual Environment

```bash
python -m venv myenv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
myenv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Create PostgreSQL Database

Open PostgreSQL SQL Shell and execute:

```sql
CREATE DATABASE student_management_db;
```

### Step 7: Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
DB_NAME=student_management_db
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost
DB_PORT=5432
```

Replace the password with your local PostgreSQL password.

### Step 8: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 9: Run Django Development Server

```bash
python manage.py runserver
```

### Step 10: Open Application

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## Database Models

The project includes the following database models:

| Model | Description |
|---|---|
| Student | Stores student information |
| Course | Stores course information |
| Enrollment | Manages student course enrollment |
| Marks | Stores subject-wise marks |
| Attendance | Maintains student attendance |

## Screenshots

Add your application screenshots to a `screenshots/` folder and display them here.

Example:

```markdown
![Student List](screenshots/student-list.png)

![Add Student](screenshots/add-student.png)
```

## Learning Outcomes

- Understanding Django project architecture.
- Working with PostgreSQL databases.
- Implementing Django ORM and database relationships.
- Developing CRUD operations.
- Creating and validating Django ModelForms.
- Designing web pages using HTML and CSS.
- Managing Python dependencies and project configuration.

## Future Enhancements

- User authentication and authorization.
- Interactive dashboard with summary cards.
- Course and enrollment management interface.
- Marks and attendance management interface.
- Student performance reports.
- Responsive frontend design.

## Author

**Aman Raju Mulla**

## License

This project is developed for educational and learning purposes.
