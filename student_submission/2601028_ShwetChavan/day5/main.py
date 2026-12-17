from fastapi import FastAPI, HTTPException  # type: ignore[reportMissingImports]
from pydantic import BaseModel  # type: ignore[reportMissingImports]
import mysql.connector  # type: ignore[reportMissingImports]
import bcrypt  # type: ignore[reportMissingImports]

app = FastAPI()

# Connect to MySQL database
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        database="IMCC",
        user="root",
        password="root"
    )


# Student model
class Student(BaseModel):
    email: str
    password: str


# Welcome endpoint
@app.get("/")
def greet():
    return {
        "message": "Welcome to Student Registration API"
    }


# Student registration endpoint
@app.post("/students")
def create_student(student: Student):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Check if student already exists
        query = "SELECT id FROM student WHERE email = %s"
        cursor.execute(query, (student.email,))

        existing_student = cursor.fetchone()

        if existing_student:
            raise HTTPException(
                status_code=409,
                detail="Student already exists"
            )

        # Hash password using bcrypt
        password_bytes = student.password.encode("utf-8")

        if len(password_bytes) > 72:
            raise HTTPException(
                status_code=400,
                detail="Password must not exceed 72 bytes"
            )

        hashed_password = bcrypt.hashpw(
            password_bytes,
            bcrypt.gensalt()
        ).decode("utf-8")

        # Insert student into MySQL
        insert_query = """
        INSERT INTO student (email, password)
        VALUES (%s, %s)
        """

        cursor.execute(
            insert_query,
            (student.email, hashed_password)
        )

        connection.commit()

        return {
            "message": "Student registered successfully"
        }

    finally:
        cursor.close()
        connection.close()


# Student login endpoint
@app.post("/login")
def login(student: Student):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Fetch student details from MySQL
        query = """
        SELECT password FROM student
        WHERE email = %s
        """

        cursor.execute(query, (student.email,))
        result = cursor.fetchone()

        if result is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid credentials"
            )

        # Get stored hashed password
        stored_password = result[0].encode("utf-8")

        # Verify entered password
        entered_password = student.password.encode("utf-8")

        if bcrypt.checkpw(entered_password, stored_password):
            return {
                "message": "Login successful"
            }

        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    finally:
        cursor.close()
        connection.close()
