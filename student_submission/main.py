from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def greet():
    return {
        "result": "everything is fine"
    }

@app.post("/add")
def add(a: int, b: int):
    return {
        "addition": a + b
    }

@app.post("/multiply")
def multiply(a: int, b: int):
    return {
        "multiplication": a * b
    }


@app.post("/divide")
def divide(a: int, b: int):
    return {
        "division": a / b
    }


@app.post("/subtract")
def subtract(a: int, b: int):
    return {
        "subtraction": a - b
    }