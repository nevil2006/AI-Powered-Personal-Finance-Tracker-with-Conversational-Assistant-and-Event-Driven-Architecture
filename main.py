from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Backend running successfully"}

@app.post("/add-expense")
def add_expense(data: dict):
    return {
        "status": "success",
        "received": data
    }