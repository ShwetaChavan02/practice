from fastapi import FastAPI  # pyright: ignore[reportMissingImports]
import mysql.connector  # pyright:ignore[reportMissingImports]
from pydantic import BaseModel  # pyright: ignore[reportMissingImports]
app = FastAPI()

# api for checking if the api is working or not
@app.get("/")
def greet():
    return {
            "result": "Welcome to Task Day 02"
        }

# Database connection checking
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="IMCC"
)
print("Database connected successfully!!!!")

# Accept teacher details from Postman and store into database
class TeacherCreate(BaseModel):
    id:str
    name: str
    subject: str

# API endpoint to create a new teacher, 
# insert records in database using postman
@app.post("/teachers")
def create_teachers(teacher: TeacherCreate):
    cursor = connection.cursor()
    query = """
    INSERT INTO teachers (id ,name , subject) 
    VALUES (%s, %s,%s)
    """
    # check table name correctly
    values = (teacher.id,teacher.name, teacher.subject)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    return {
        "message": "Teacher inserted successfully"
    }

# API endpoint to update a teacher in the database
# go to postman, select PUT method, paste url, 
# enter teacher_id in url, and provide updated teacher details in request body  
# example query for update teacher details in postman
# {
#     "id": "5",
#     "name": "Prathamesh",
#     "subject": "MCA"
# }
@app.put("/teachers/{teacher_id}")
def update_teachers(teacher_id: str, teacher: TeacherCreate):
    cursor = connection.cursor()
    query = """
    UPDATE teachers 
    SET name = %s, subject = %s 
    WHERE id = %s
    """
    values = (teacher.name, teacher.subject, teacher_id)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    return {
        "message": "Teacher updated successfully"
    }
    