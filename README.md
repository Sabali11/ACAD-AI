# ACAD-AI Backend API

**Version:** 1.0.0  
**OpenAPI Specification:** OAS 3.0  

---

## Overview

The **ACAD-AI Backend API** powers an **Online Examination Platform**. It provides endpoints for:

- **Student accounts management**  
- **Exams and exam scheduling**  
- **Exam attempts and student answers**

All endpoints are documented using **Swagger (OpenAPI 3.0)** for easy testing and inspection.

---

## API Documentation

| **Feature**                     | **URL**                      |
|---------------------------------|------------------------------|
| OpenAPI Schema (raw JSON)        | `/api/schema/`               |
| Swagger UI (interactive)         | `/api/docs/`                 |
| Redoc UI                         | `/api/redoc/`                |

---

## API Endpoints

### Accounts

| **Method** | **Endpoint**                | **Description**             |
|------------|----------------------------|-----------------------------|
| POST       | `/api/accounts/register/`   | Register a new student      |
| POST       | `/api/accounts/login/`      | Login a student             |
| GET        | `/api/accounts/profile/`    | Get current student profile |

---

### Exams

| **Method** | **Endpoint**                | **Description**                 |
|------------|----------------------------|---------------------------------|
| GET        | `/api/exams/exams/`        | List all exams                  |
| POST       | `/api/exams/exams/`        | Create a new exam               |
| GET        | `/api/exams/exams/{id}/`   | Retrieve a single exam          |
| PUT        | `/api/exams/exams/{id}/`   | Update an exam                  |
| PATCH      | `/api/exams/exams/{id}/`   | Partial update of an exam       |
| DELETE     | `/api/exams/exams/{id}/`   | Delete an exam                  |

---

### Exam Attempts

| **Method** | **Endpoint**                   | **Description**                     |
|------------|--------------------------------|-------------------------------------|
| GET        | `/api/exam-attempts/`          | List all exam attempts              |
| POST       | `/api/exam-attempts/`          | Create a new exam attempt           |
| GET        | `/api/exam-attempts/{id}/`     | Retrieve a single exam attempt      |
| PUT        | `/api/exam-attempts/{id}/`     | Update an exam attempt              |
| PATCH      | `/api/exam-attempts/{id}/`     | Partial update of an exam attempt   |
| DELETE     | `/api/exam-attempts/{id}/`     | Delete an exam attempt              |

---

### Student Answers

| **Method** | **Endpoint**                   | **Description**                     |
|------------|--------------------------------|-------------------------------------|
| GET        | `/api/student-answers/`        | List all student answers            |
| POST       | `/api/student-answers/`        | Submit a new answer                 |
| GET        | `/api/student-answers/{id}/`   | Retrieve a student answer           |
| PUT        | `/api/student-answers/{id}/`   | Update a student answer             |
| PATCH      | `/api/student-answers/{id}/`   | Partial update of a student answer  |
| DELETE     | `/api/student-answers/{id}/`   | Delete a student answer             |

---

## Getting Started

1. **Start the backend server:**
2. python manage,py runserver


Open the API docs:
Swagger UI: http://127.0.0.1:8000/api/docs/
Redoc: http://127.0.0.1:8000/api/redoc/
```bash
python manage.py runserver
