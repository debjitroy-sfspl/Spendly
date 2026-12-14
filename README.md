# Spendly – Personal Expense Management System

Spendly is a full-stack personal finance management application designed to help users track income, manage expenses, set monthly budgets, and monitor their financial position through an interactive dashboard.

## Features

### Authentication
- User registration and login.
- JWT-based authentication.
- Protected routes and user-specific data access.

### Expense Management
- Create, view, update, and delete expenses.
- Assign expenses to categories.
- Track expense amounts, dates, and notes.

### Income Management
- Record and manage income transactions.
- Track actual income received.
- Automatically record initial income during registration.

### Balance Management
- Track available balance.
- Add additional balance adjustments.
- Carry forward the accumulated balance through the transaction ledger.

### Budget Management
- Create monthly budgets for expense categories.
- View, update, and delete budgets.
- Prevent duplicate budgets for the same category and month.

### Dashboard and Analytics
- Available Balance.
- Monthly Income.
- Monthly Expenses.
- Total Savings.
- Monthly Spending Chart.
- Category-wise Expense Breakdown.
- Budget Overview.

## Technology Stack

### Frontend
- React
- Vite
- Tailwind CSS
- Axios
- React Router
- Recharts
- Lucide React

### Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- Alembic
- JWT Authentication

### Database
- PostgreSQL

## Project Structure

```text
spendly/
├── backend/
│   ├── src/
│   │   ├── api/
│   │   ├── application/
│   │   ├── domain/
│   │   ├── adapters/
│   │   └── ports/
│   ├── migrations/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── database/
│   └── schema.sql
│
├── README.md
└── .gitignore
```

## Database Schema

The application uses PostgreSQL with the following tables:

| Table | Description |
|---|---|
| users | Stores user account information |
| categories | Stores user-specific expense categories |
| expenses | Stores expense transactions |
| incomes | Stores income transactions |
| balance_adjustments | Stores additional balance entries |
| budgets | Stores monthly category budgets |

The complete PostgreSQL database structure is available in:

`database/schema.sql`

This file contains table definitions, relationships, constraints, and indexes without personal transaction data.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/debjitroy-sfspl/Spendly.git
cd spendly
```

### 2. Backend Setup

```bash
cd backend

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory.

Configure the required values according to your backend settings, including:

- DATABASE_URL
- SECRET_KEY
- ALGORITHM
- ACCESS_TOKEN_EXPIRE_MINUTES
- CORS_ORIGINS
- DEBUG

Use your own PostgreSQL credentials and a secure secret key. Never commit `.env` to GitHub.

### 4. Run Database Migrations

```bash
alembic upgrade head
```

### 5. Start the Backend

```bash
uvicorn src.main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

Swagger API Documentation:

`http://127.0.0.1:8000/docs`

### 6. Frontend Setup

Open another terminal:

```bash
cd frontend

npm install
npm run dev
```

Open the frontend URL displayed by Vite in your terminal.

## API Overview

| Module | Endpoints |
|---|---|
| Authentication | `/auth/` |
| Categories | `/categories/` |
| Expenses | `/expenses/` |
| Income | `/income/` |
| Balance Adjustments | `/balance-adjustments/` |
| Budgets | `/budgets/` |
| Dashboard | `/dashboard/` |

For detailed request and response documentation, run the backend and visit `/docs`.

## Architecture

Spendly follows a layered Clean Architecture approach:

- **Domain:** Core business entities and rules.
- **Application:** Use cases and business workflows.
- **Ports:** Repository interfaces.
- **Adapters:** Database persistence implementations.
- **API:** HTTP routes, request validation, and responses.

This separation helps keep business logic independent of database and API implementation details.

## Financial Calculation

Spendly calculates available balance using:

```text
Available Balance =
Total Income
+ Total Balance Adjustments
- Total Expenses
```

Monthly income and expenses are calculated using transactions recorded during the current calendar month.

## Future Improvements

- CSV transaction export.
- Historical monthly financial summaries.
- Enhanced budget analytics.
- Automated testing and expanded test coverage.
- Deployment and production configuration.

## License

This project is available for educational and portfolio purposes.
