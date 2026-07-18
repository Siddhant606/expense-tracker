# Expense Tracker

A production-style full-stack Expense Tracker application built using Django REST Framework, Microsoft SQL Server, and React.

The project is being developed with clean architecture, service-layer design, JWT authentication, and RESTful APIs.

---

## Features

### Authentication
- User Registration
- JWT Login
- User Profile
- Protected APIs

### Transaction Management
- Create Transaction ✅
- List Transactions (In Progress)
- Update Transaction (Planned)
- Delete Transaction (Planned)

### Future Features
- CSV Upload
- Analytics Dashboard
- Charts & Reports
- Monthly Expense Summary
- Category-wise Analytics
- Docker Deployment
- CI/CD Pipeline

---

## Tech Stack

### Backend
- Python 3.12
- Django
- Django REST Framework
- Microsoft SQL Server
- JWT Authentication
- pyodbc
- mssql-django

### Frontend (Planned)
- React
- Tailwind CSS

### Tools
- Git
- GitHub
- Postman
- VS Code

---

## Project Structure

```text
ExpenseTracker/
│
├── backend/
│   ├── accounts/
│   ├── analytics/
│   ├── common/
│   ├── config/
│   ├── transactions/
│   ├── uploads/
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│
├── README.md
└── .gitignore
```

---

## Current Progress

- [x] Project Setup
- [x] SQL Server Integration
- [x] JWT Authentication
- [x] User Registration
- [x] User Login
- [x] User Profile API
- [x] Transaction Create API
- [ ] Transaction List API
- [ ] Filtering
- [ ] Pagination
- [ ] CSV Upload
- [ ] Analytics Dashboard
- [ ] Docker
- [ ] Deployment

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
```

### Go to backend

```bash
cd backend
```

### Create virtual environment

```bash
python -m venv .venv
```

### Activate virtual environment

Windows

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the server

```bash
python manage.py runserver
```

---

## API Endpoints

| Method | Endpoint | Status |
|---------|----------|--------|
| POST | /api/register/ | ✅ |
| POST | /api/login/ | ✅ |
| GET | /api/profile/ | ✅ |
| POST | /api/v1/transactions/ | ✅ |
| GET | /api/v1/transactions/ | 🚧 |

---

## License

MIT License