
from fastapi import FastAPI, HTTPException  # type: ignore
from pydantic import BaseModel, EmailStr  # type: ignore
import mysql.connector

app = FastAPI()


# Define Student BaseModel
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


@app.post("/student")
def add_student(student: Student):

    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="IMCC"
        )

        cursor = connection.cursor()

        # SQL Insert Query
        query = """
            INSERT INTO students (id, name, email, course)
            VALUES (%s, %s, %s, %s)
        """

        values = (
            student.id,
            student.name,
            student.email,
            student.course
        )

        # Execute query
        cursor.execute(query, values)

        # Save changes
        connection.commit()

        cursor.close()
        connection.close()

        return {
            "message": "Student inserted successfully",
            "inserted_data": {
                "id": student.id,
                "name": student.name,
                "email": str(student.email),
                "course": student.course
            }
        }

    except mysql.connector.Error as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
