# create a student registration api

from fastapi import FastAPI  # type: ignore[import-not-found]
from pydantic import BaseModel  # type: ignore[import-not-found]

app = FastAPI()
class Student(BaseModel):
    email: str
    password: str

# check if student already exists
students_db = []

# # to store values in database
# import mysql.connector  # pyright: ignore[reportMissingImports]

# connection = mysql.connector.connect(
#     host="localhost",
#     database="IMCC",
#     username="root",
#     password="root"
# )

# print("Database connected successfully")

# welcome endpoint
@app.get("/")
def greet():
    return {"message":"Welcome to the Student Registration API"}

@app.post("/students")
def create_student(student: Student):
    # Check if student already exists
    # insert example query 
    # # {
    # "email": "example@gmail.com", 
    # "password": "your_password"
    # }
    # login works only after the student is registered
    for s in students_db:
        if s.email == student.email:
            return {"message": "Student already exists"}
    
    students_db.append(student)
    return {"message": "Student created successfully"}

# login endpoint
@app.post("/login")
def login(student: Student):
    # Check if student exists
    for s in students_db:
        if s.email == student.email and s.password == student.password:
            return {"message": "Login successful"}
    return {"message": "Invalid credentials"}

