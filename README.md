# Scalable Task Management API

## Tech Stack
- Django
- Django REST Framework
- SimpleJWT
- SQLite

## Setup Instructions

git clone <repo-url>
cd project-folder
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver



## Authentication APIs
- POST /api/auth/register/
- POST /api/auth/login/
- POST /api/auth/refresh/

## Task APIs
- POST /api/tasks/
- GET /api/tasks/
- GET /api/tasks/{id}/
- PATCH /api/tasks/{id}/
- DELETE /api/tasks/{id}/
- Filter /api/tasks/?status=pending
- Filter /api/tasks/?priority=high
- Search /api/tasks/?search=

## Features
- JWT Authentication
- Task CRUD
- Pagination
- Filtering
- Search
- Role-Based Access Control
- Logging
- Error Handling
- Database Optimization