![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.136.3-009688)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-336791)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.50-D71F00)

# 📚 Study Tracker Backend

A production-oriented backend application built with **FastAPI** that provides secure user authentication and personal note management through a RESTful API.

This project was built to strengthen backend engineering fundamentals before moving into cloud-native technologies such as Docker, AWS, Infrastructure as Code, and CI/CD.

---

## ✨ Features

- User Registration
- Secure Login & Logout
- JWT Authentication
- Access & Refresh Tokens
- Cookie-based Authentication
- Password Hashing
- Protected Routes
- CRUD Operations for Notes
- User ↔ Notes One-to-Many Relationship
- Cascade Delete
- Dependency Injection
- Environment-based Configuration
- Modular Project Structure
- PostgreSQL Database Integration
- Request Validation using Pydantic

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python 3 |
| Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | JWT (Access & Refresh Tokens) |
| Password Hashing | pwdlib |
| Validation | Pydantic |
| Configuration | pydantic-settings |
| ASGI Server | Uvicorn |

---

## 📂 Project Structure

```text
study-tracker-backend/
│
├── Routers/
│   ├── auth.py
│   ├── note.py
│   └── user.py
│
├── Schemas/
│   ├── auth.py
│   ├── note.py
│   └── user.py
│
├── assets/
│   ├── diagrams/
│   └── screenshots/
│
├── .env.example
├── .gitignore
├── config.py
├── database.py
├── LICENSE
├── main.py
├── models.py
├── README.md
├── requirements.txt
└── security.py
```

## 🗄️ Database Design

The application consists of two primary entities.

- **User**
- **Note**

Each user can own multiple notes.

Each note belongs to exactly one user.

An Entity Relationship (ER) Diagram is available below.

![ER Diagram](assets/diagrams/er-diagram.png)

---

## 🔐 Authentication Flow

Authentication is implemented using JWT Access Tokens and Refresh Tokens stored inside HTTP-only cookies.

Workflow:

1. User logs in using email and password.
2. Password is verified.
3. Access Token and Refresh Token are generated.
4. Tokens are stored as secure cookies.
5. Protected routes verify the Access Token.
6. When the Access Token expires, the Refresh Token issues a new one.

Authentication Flow Diagram:

![Authentication Flow](assets/diagrams/auth-flow.png)

---

## 🏗️ Application Architecture

The following diagram illustrates how the different components interact within the application.

![Architecture](assets/diagrams/architecture.png)

---

## 🚀 Getting Started

### Clone Repository

```bash
git clone https://github.com/Manjot-kaur1/study-tracker-backend.git
```

```bash
cd study-tracker-backend
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create a `.env` file using `.env.example`.

Example:

```env
DATABASE_URL=

SECRET_KEY=

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

### Run the Application

```bash
uvicorn main:app --reload
```

Visit:

```
http://127.0.0.1:8000/docs
```

for the interactive Swagger UI.

---

## 📸 Screenshots

Swagger UI

![Swagger](assets/screenshots/swagger-ui.png)

Project Structure

![Project Structure](assets/screenshots/project-structure.png)

Database Schema

![Database Schema](assets/screenshots/database-schema.png)

---

## 📌 Future Improvements

This project intentionally stops at the backend foundation.

Upcoming versions will include:

- Docker
- Docker Compose
- Production-ready Deployment
- AWS
- Nginx Reverse Proxy
- HTTPS
- CI/CD Pipelines
- Monitoring & Logging
- Frontend Integration

---

## 👨‍💻 Author

**Manjot kaur**

Aspiring Cloud Engineer | Backend Developer

Currently focused on building production-ready backend systems before transitioning into Cloud Engineering and DevOps.