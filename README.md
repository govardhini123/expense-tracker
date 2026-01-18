# Expense Tracker

A simple full-stack Expense Tracker application built as part of a technical assessment.

## Features
- Add expenses with amount, category, description, and date
- View all expenses in a table
- Automatically calculates total expenses
- REST API with Swagger documentation

## Tech Stack
- **Backend:** Python, FastAPI
- **Frontend:** HTML, JavaScript
- **Server:** Uvicorn

## Project Structure

expense-tracker/
│
├── backend/
│ └── main.py
│
├── frontend/
│ └── index.html
│
├── .gitignore
├── README.md
└── venv/ (ignored)


## How to Run the Project

### Backend
```bash
cd backend
uvicorn main:app --reload


### backend will run at

http://127.0.0.1:8000

#Frontend

#Open the following file in a browser:

frontend/index.html

API Endpoints

POST /expenses — Add a new expense

GET /expenses — Retrieve all expenses

Notes

This project uses an in-memory store for simplicity

Virtual environment (venv) is excluded from version control