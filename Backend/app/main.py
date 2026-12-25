
from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.database import Base, engine, get_db
from app.models.expense import Expense
from app.api.expenses import router as expense_router


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="ExpenseFlow API",
    description="Personal Finance and Expense Tracker Backend",
    version="1.0.0"
)

app.include_router(expense_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to ExpenseFlow!",
        "status": "Backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "ExpenseFlow"
    }


# Check database connection
@app.get("/db-check")
def database_check(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "database": "connected",
        "status": "healthy"
    }
