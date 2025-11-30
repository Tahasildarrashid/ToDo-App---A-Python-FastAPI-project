# ToDo App - A Python FastAPI, SQLAlchemy Web App

## Overview

This project is a **ToDo application** built using **FastAPI** as the web framework, **SQLAlchemy ORM** for database interactions, and **SQLite** as the database engine.  
It supports full **CRUD operations** for managing tasks and includes a simple **authentication system** with password hashing and verification using **Passlib (bcrypt)**.

---

## Features
- ✅ FastAPI backend
- ✅ SQLAlchemy ORM models
- ✅ SQLite database engine
- ✅ CRUD operations for ToDo items
- ✅ User authentication with hashed passwords
- ✅ Password verification using `bcrypt_context.verify()`
- ✅ Password hashing using `bcrypt_context.hash()`
- ✅ User management endpoints (CRUD for users)
---

## Tech Stack
- **Python** – A Dynamically typed OOPS Language
- **FastAPI** – modern Python web framework
- **SQLAlchemy ORM** – database modeling and queries
- **SQLite** – lightweight database engine
- **Passlib (bcrypt)** – secure password hashing and verification
- **Pydantic** – request validation

---

## Authentication Flow

### User Signup
- User sends plain password in request.
- Only the hashed password is stored in the database.
- Password is hashed using:
  ```python
   bcrypt_context.hash(password)
  ```

### User Login
- User submits username and password via `/auth/token`.
- The app fetches the stored hash from the database.
- Password is verified using:
  ```python
  bcrypt_context.verify(plain_password, user.hashed_password)
  ```
---
### Steps to run the Application
---

1. **Start the FastAPI web application**
   ```bash
      fastapi dev main.py
   ```

2. **Start the SQLite database engine**
    ```bash
      sqlite3 todosapp.db
    ```
---

### End Points Details
1. **Auth End points**

![alt text](image.png)

2. **ToDo's End points**

![alt text](image-1.png)

3. **Database**

![alt text](image-3.png)
---