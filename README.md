# JobTrack – Job Application Tracking System

A full-stack Job Application Tracking System built using **Python, Django, Django REST Framework, and PostgreSQL**.

JobTrack helps users manage job applications, track application progress, maintain resumes, and monitor their job search through analytics.

## Live Demo

- **Live Website:** https://jobtrack-vcc3.onrender.com/login/
- **Swagger API Documentation:** https://jobtrack-vcc3.onrender.com/api/docs/
- **GitHub Repository:** https://github.com/samridhi-star/JobTrack

## Screenshots

### 1. Login Page

![Login Page](screenshots/login.png)

### 2. Signup Page

![Signup Page](screenshots/signup.png)

### 3. Dashboard

![Dashboard](screenshots/dashboard.png)

### 4. Application List

![Application List](screenshots/applications.png)

### 5. Add Application

![Add Application](screenshots/add-application.png)

### 6. Swagger API Documentation

![Swagger API Documentation](screenshots/swagger.png)

## Features

### 1. User Authentication
- User Registration and Login
- Secure Password Management
- Token-Based API Authentication
- User-specific Data Access

### 2. Job Application Management
- Add, View, Update and Delete Applications
- Track Application Status:
  - Applied
  - Interview
  - Selected
  - Rejected
- Search Applications by Company or Role
- Filter Applications by Status
- Sorting and Pagination

### 3. Additional Features
- User Profile Management
- Resume Upload and Management
- Application Status History
- Application Analytics Dashboard
- Database Transactions
- API Validation and Error Handling

### 4. REST API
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
| Deployment | Render |
| Database Hosting | Neon PostgreSQL |
| Version Control | Git, GitHub |
| Development Tools | VS Code |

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
├── screenshots/
│   ├── login.png
│   ├── signup.png
│   ├── dashboard.png
│   ├── applications.png
│   ├── add-application.png
│   └── swagger.png
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/samridhi-star/JobTrack.git
cd JobTrack
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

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

Use your own PostgreSQL database credentials.

**Important:** Never upload your `.env` file or database credentials to GitHub.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## API Documentation

Live Swagger documentation:

https://jobtrack-vcc3.onrender.com/api/docs/

Live API schema:

https://jobtrack-vcc3.onrender.com/api/schema/

For local development:

```text
http://127.0.0.1:8000/api/docs/
http://127.0.0.1:8000/api/schema/
```

## Main API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/login/` | Token Login |
| GET, POST | `/api/` | List and Create Applications |
| GET, PUT, PATCH, DELETE | `/api/<id>/` | Manage Application |
| GET, PATCH | `/api/profile/` | User Profile |
| POST | `/api/change-password/` | Change Password |
| GET, POST, DELETE | `/api/resume/` | Resume Management |
| GET, POST | `/api/<id>/history/` | Application Status History |
| GET | `/api/analytics/` | Application Analytics |

Protected endpoints require token authentication.

## Running Tests

Run the automated test suite using:

```bash
python manage.py test
```

## Deployment

JobTrack is deployed using:

- **Render** – Web application hosting
- **Neon** – PostgreSQL database hosting

Production environment variables are configured securely through the Render dashboard.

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
- Deployment and PostgreSQL Integration

## Author

**Samridhi Bansal**

Computer Science Engineering Student

JobTrack is a personal learning project developed to strengthen practical backend development and full-stack development skills.