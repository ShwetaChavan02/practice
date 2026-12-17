
from fastapi import FastAPI  # type: ignore[import-not-found]
from fastapi.middleware.cors import CORSMiddleware  # type: ignore[import-not-found]
from pydantic import BaseModel  # type: ignore[import-not-found]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class calciinput(BaseModel):
    a: int
    b: int


@app.get("/")
def greet():
    return {"result": "Everything is fine"}


@app.post("/add")
def add(input_data: calciinput):
    return {"result": input_data.a + input_data.b}


@app.post("/multiply")
def multiply(input_data: calciinput):
    return {"result": input_data.a * input_data.b}


@app.post("/divide")
def divide(input_data: calciinput):
    if input_data.b == 0:
        return {"error": "Cannot divide by zero"}

    return {"result": input_data.a / input_data.b}


@app.post("/subtract")
def subtract(input_data: calciinput):
    return {"result": input_data.a - input_data.b}
