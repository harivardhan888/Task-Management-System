# Task Management System Backend

## 🚀 Overview
A scalable, production-ready task management backend built with **FastAPI**, **SQLAlchemy**, and **PostgreSQL**. Designed to demonstrate advanced backend engineering concepts including JWT authentication, Role-Based Access Control (RBAC), database migrations, and clean architecture.

## ⚙️ Tech Stack
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (High-performance, async)
- **Database**: PostgreSQL
- **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/)
- **Authentication**: OAuth2 with JWT (JSON Web Tokens)
- **Validation**: Pydantic
- **Migrations**: Alembic

## ✨ Core Features
- **🔐 User Management**:
  - Secure Registration & Login
  - JWT Token generation & validation
  - **RBAC**: Admin vs User roles (Users see only their tasks; Admins see all)
- **📋 Task Management**:
  - **CRUD**: Create, Read, Update, Delete tasks
  - **Workflows**: Transitions between `TODO`, `IN_PROGRESS`, `DONE`
  - **Filtering**: sorting by status and priority
- **🛡️ Security**:
  - Password Hashing (bcrypt)
  - Protected Routes via Dependency Injection


## 📖 API Documentation & Usage

The API comes with an interactive Swagger UI.

1. **Open Docs**: Go to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

2. **Register a User**:
   - Use `POST /api/v1/auth/register`
   - Enter an email and password.

3. **Login & Authorize**:
   - Click the green **Authorize** button at the top right.
   - **Username**: Your email
   - **Password**: Your password
   - **Client ID/Secret**: Leave empty.
   - Click **Authorize**.
   - *Alternative*: Use `POST /api/v1/auth/login` to get a token, then click Authorize and enter `Bearer <YOUR_TOKEN>` if manual entry is required.

4. **Manage Tasks**:
   - Now that you are authorized, you can use `POST /api/v1/tasks/` to create tasks.
   - Use `GET /api/v1/tasks/` to see them.

## 📂 Project Structure
```
app/
├── api/
│   └── v1/
│       ├── endpoints/  # Route handlers (Auth, Tasks)
│       └── api.py      # Router aggregation
├── core/               # Config, Security, Hashing
├── db/                 # Database session & Base models
├── models/             # SQLAlchemy Database Models
├── schemas/            # Pydantic Response/Request Models
├── services/           # Business Logic Layer
└── main.py             # App entry point
```

## 🧠 Engineering Concepts Demonstrated
- **Separation of Concerns**: distinctive layers for API (Routes), Schemas (Validation), Services (Business Logic), and Models (Data).
- **Dependency Injection**: Used heavily in FastAPI for DB sessions and current user retrieval.
- **RESTful Design**: Proper use of HTTP verbs (GET, POST, PUT, DELETE, PATCH) and status codes.
