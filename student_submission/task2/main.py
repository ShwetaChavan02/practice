
from fastapi import FastAPI  # type: ignore[import]
from pydantic import BaseModel, EmailStr  # type: ignore[import]

app = FastAPI()

# Define Base Model
class Student(BaseModel):
    id: str
    name: str
    email: EmailStr
    course: str


@app.get("/")
def home():
    return {
        "message": "Welcome to Task 2 API",
        "result": "Everything is working fine"
    }


# API endpoint to accept and return student data
@app.post("/student")
def add_student(student: Student):
    return {
        "message": "Data received successfully",
        "inserted_data": {
            "id": student.id,
            "name": student.name,
            "email": student.email,
            "course": student.course
        }
    }
