from fastapi import FastAPI  # pyright: ignore[reportMissingImports]
import mysql.connector  # pyright:ignore[reportMissingImports]
from pydantic import BaseModel  # pyright: ignore[reportMissingImports]
app = FastAPI()

# api for checking if the api is working or not
@app.get("/")
def greet():
    return {
            "result": "Welcome to Day 03"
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
# go to postman, select POST method, paste url, 
# example query for inserting teacher details in postman
# {
#     "id": "5",
#     "name": "Prathamesh",
#     "subject": "MCA"
# }
# hit send button to insert teacher details into database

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


# endpoint to fetch all teachers from the database
# go to postman, select GET method, paste url, and click send

@app.get("/teachers")
def get_teachers():
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM teachers")
    teachers = cursor.fetchall()
    cursor.close()
    return teachers

# API endpoint to update a teacher in the database
# go to postman, select PUT method, paste url, 
# enter teacher_id in url, and provide updated teacher details in request body  
# query body example:
# {
#     "id": "Shweta",
#     "name": "Shweta",
#     "subject": "Math"
# }

@app.put("/teachers/{id}")
def update_teachers(id: str, teacher: TeacherCreate):
    cursor = connection.cursor()
    query = """
    UPDATE teachers 
    SET name = %s, subject = %s 
    WHERE id = %s
    """
    values = (teacher.name, teacher.subject, id)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    return {
        "message": "Teacher updated successfully"
    }

# API endpoint to delete a teacher in the database
# go to postman, select DELETE method, paste url, 
# enter teacher_id in url, and click send

@app.delete("/teachers/{id}")
def delete_teachers(id: str):
    cursor = connection.cursor()
    query = """
    DELETE FROM teachers 
    WHERE id = %s
    """
    cursor.execute(query, (id,))
    connection.commit()
    cursor.close()
    return {
        "message": "Teacher deleted successfully"
    }
