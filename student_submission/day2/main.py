from fastapi import FastAPI
import mysql.connector  # pyright:ignore[reportMissingImports]
from pydantic import BaseModel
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

# API endpoint to get all teachers from database
# fetches data inserted into database using postman
# to run: go to web server , paste url/apiname
@app.get("/teachers")
def get_teachers():
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM teachers")
    teachers = cursor.fetchall()
    cursor.close()
    return teachers