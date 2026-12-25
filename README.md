# JobTrack – Job Application Tracking System

A full-stack Job Application Tracking System built using **Python, Django, Django REST Framework and PostgreSQL**.

JobTrack helps users manage their job applications, track application progress, maintain resumes and monitor their job search through analytics.

## Features

### User Authentication
- User Registration and Login
- Secure Password Management
- Token-Based API Authentication
- User-specific Data Access

### Job Application Management
- Add, View, Update and Delete Applications
- Track Application Status:
  - Applied
  - Interview
  - Selected
  - Rejected
- Search Applications by Company or Role
- Filter Applications by Status
- Sorting and Pagination

### Additional Features
- User Profile Management
- Resume Upload and Management
- Application Status History
- Application Analytics Dashboard
- Database Transactions
- API Validation and Error Handling

### REST API
- Django REST Framework
- Token Authentication
- CRUD APIs
- Swagger API Documentation
- Automated API Testing

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend | Django |
| REST APIs | Django REST Framework |
| Database | PostgreSQL |
| Frontend | HTML, CSS, Bootstrap |
| API Documentation | drf-spectacular, Swagger UI |
| Tools | VS Code, Git, GitHub |

## Project Structure

```text
JobTrack/
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── api/
│   ├── migrations/
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
│
├── JobTrack/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/JobTrack.git
cd JobTrack
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Configure the following variables:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

Use your own PostgreSQL database credentials. Never upload your `.env` file to GitHub.

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## API Documentation

Swagger documentation is available at:

```text
http://127.0.0.1:8000/api/docs/
```

API schema:

```text
http://127.0.0.1:8000/api/schema/
```

### Main API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/login/` | Token Login |
| GET, POST | `/api/` | List and Create Applications |
| GET, PUT, PATCH, DELETE | `/api/<id>/` | Manage Application |
| GET, PATCH | `/api/profile/` | User Profile |
| POST | `/api/change-password/` | Change Password |
| GET, POST, DELETE | `/api/resume/` | Resume Management |
| GET | `/api/<id>/history/` | Application Status History |
| GET | `/api/analytics/` | Application Analytics |

Protected endpoints require token authentication.

## Running Tests

Run the automated test suite using:

```bash
python manage.py test
```

## Learning Outcomes

Through this project, I practised:

- Django Backend Development
- REST API Development
- Authentication and Authorization
- Database Design and ORM
- Query Optimization
- Database Transactions
- API Testing
- API Documentation
- Frontend Integration
- Application Security

## Author

**Samridhi Bansal**

Computer Science Engineering Student

---

*JobTrack is a personal learning project developed to strengthen practical backend development and full-stack development skills.*