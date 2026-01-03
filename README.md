# Secure Multi-Tenant Task Management System

## Objective
A production-grade secure Django + DRF system supporting:
- Multi-tenant isolation (Company Based)
- Role-Based Access
- Secure Authentication
- API Abuse Prevention / Rate Limiting
- Strict Task Permission Rules

---

## Roles & Rules
### Manager
- Can Sign Up
- Can Login / Logout
- Can Create Reportees
- Can Create Tasks
- Can Assign Tasks
- Can Update Any Task Status

### Reportee
- Can Login / Logout
- Can View Assigned Tasks
- Can ONLY Mark Status = COMPLETED

---

## Data Model
### User
- username
- password
- role (MANAGER / REPORTEE)
- company (Tenant Identifier)
- timestamps

### Task
- title
- description
- status (DEV / TEST / STUCK / COMPLETED)
- categories (JSON)
- assigned_to
- created_by
- company
- soft delete flag
- timestamps

---

## Company Isolation Strategy
Every user belongs to a `company`
Every task contains `company`
All queries enforce:

No user can access tasks of another company.

---

## Rate Limiting
Implemented using DRF Custom Throttles.

### Per IP
Example: `200/min`

### Per User
Auth = 10/min
Create = 20/min
List = 60/min
Default = 100/min

Returns `HTTP 429 Too Many Requests`

Configurable in `settings.RATELIMITS`

---

## Security Practices
- Django Auth
- Session Authentication
- Custom Permission Classes
- Company Isolation
- Restricted Reportee Permissions
- No anonymous access to tasks
- Soft delete to avoid data loss

---

## Setup Instructions
- git clone <repo>
- cd secure_task_system
- pip install -r requirements.txt
- python manage.py makemigrations
- python manage.py migrate
- python manage.py runserver


---

## API Endpoints
### Auth
POST `/api/signup/`
POST `/api/login/`
POST `/api/logout/`

### Manager Actions
POST `/api/create-reportee/`
POST `/api/tasks/`
GET `/api/tasks/`
PATCH `/api/tasks/<id>/`

### Reportee
GET `/api/tasks/`
PATCH `/api/tasks/<id>/` (Only COMPLETED allowed)

---

