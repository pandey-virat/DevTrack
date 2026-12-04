# DevTrack — Engineering Issue Tracking API

DevTrack is a Django-based backend API for tracking engineering issues. It allows engineers to register as reporters, create issues, assign priorities, and track issue statuses.

The project uses Python OOP principles and JSON files for data persistence.

## Technologies Used

- Python
- Django
- Django REST Framework
- JSON
- Postman
- Git and GitHub

## Project Structure

```text
TASK_APPLICATION/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── issues/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── issues.json
├── reporters.json
├── manage.py
└── .gitignore
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/pandey-virat/DevTrack.git
cd DevTrack
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install django djangorestframework
```

### 4. Run the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## Data Model and OOP Design

The application contains two main entities:

**Reporter**
- id
- name
- email
- team

**Issue**
- id
- title
- description
- status
- priority
- reporter_id

One Reporter can create multiple Issues. The relationship is maintained using `reporter_id` inside the Issue object.

### OOP Concepts Implemented

- **Abstraction:** `BaseEntity` is an abstract base class containing `validate()` and `to_dict()`.
- **Inheritance:** `Reporter` and `Issue` inherit from `BaseEntity`.
- **Method Overriding:** `CriticalIssue` and `LowPriorityIssue` override the `describe()` method.
- **Validation:** Entity classes validate their data before persistence.

### Design Decision

I used JSON files instead of Django ORM models for data persistence because the assignment focuses on understanding Python OOP concepts, inheritance, validation, and basic API development. This keeps the storage layer simple while allowing the entity classes to manage their own validation and behavior.

## API Endpoints

Base URL: `http://127.0.0.1:8000/api/`

### Reporter Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/reporters/` | Create a reporter |
| GET | `/reporters/` | Retrieve all reporters |
| GET | `/reporters/?id=1` | Retrieve a reporter by ID |

### Issue Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/issues/` | Create a new issue |
| GET | `/issues/` | Retrieve all issues |
| GET | `/issues/?id=1` | Retrieve an issue by ID |
| GET | `/issues/?status=open` | Filter issues by status |

## Sample API Request

### Create a Critical Issue

**POST** `/api/issues/`

Request body:

```json
{
    "id": 1,
    "title": "Login button not working on mobile",
    "description": "Users on iOS 17 cannot tap the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1
}
```

Successful response: `201 Created`

```json
{
    "id": 1,
    "title": "Login button not working on mobile",
    "description": "Users on iOS 17 cannot tap the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1,
    "message": "[URGENT] Login button not working on mobile — needs immediate attention"
}
```

## Validation and Error Handling

The API handles invalid input and missing records.

Examples:

- Empty issue title returns `400 Bad Request`.
- Invalid status returns `400 Bad Request`.
- Invalid priority returns `400 Bad Request`.
- Missing issue returns `404 Not Found`.
- Duplicate IDs are rejected.

Example error response:

```json
{
    "error": "Invalid priority"
}
```

## Postman Testing

All API endpoints were tested using Postman.

### Successful API Request

Add a screenshot of a successful request here.

### Failed API Request

Add a screenshot of a validation failure here.

## Data Persistence

The application stores records in two JSON files:

- `reporters.json` — stores reporter records.
- `issues.json` — stores issue records.

Data is read from and written to these files through the API views.

---

**Repository:** https://github.com/pandey-virat/DevTrack

**Author:** Virat Pandey
