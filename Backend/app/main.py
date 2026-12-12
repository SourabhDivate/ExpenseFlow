from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI(
    title="ExpenseFlow API",
    description="Personal Finance and Expense Tracker Backend",
    version="1.0.0"
)


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to ExpenseFlow!",
        "status": "Backend is running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "ExpenseFlow"
    }
