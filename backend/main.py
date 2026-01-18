from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# 🔹 CORS FIX (IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------
# Expense model
class Expense(BaseModel):
    amount: float
    category: str
    description: str
    date: str

expenses = []

# -----------------------
@app.get("/")
def root():
    return {"message": "Expense Tracker API is running"}

@app.post("/expenses")
def add_expense(expense: Expense):
    expenses.append(expense)
    return {"status": "added"}

@app.get("/expenses")
def get_expenses():
    return expenses
