# Spendly

**Spend smart. Live better.**

Spendly is a full-stack personal expense management application designed to help users track expenses, manage categories, analyze monthly spending, and maintain budgets.

## Features

- User registration and JWT authentication
- Personal expense and category management
- Monthly spending summaries
- Date-range and category filters
- Pagination
- Secure per-user data access
- Monthly category budgets
- CSV expense export

## Technology Stack

### Backend
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pytest

### Frontend
- React
- Vite
- Tailwind CSS
- Axios
- Recharts
- Framer Motion

### Infrastructure
- Docker
- Docker Compose

## Architecture

Spendly follows Clean Architecture principles:

- Domain
- Application
- Ports
- Adapters
- API

## Project Structure

```text
spendly/
├── backend/
├── frontend/
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## Project Status

Under active development.