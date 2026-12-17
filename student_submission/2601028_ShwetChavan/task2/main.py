
from fastapi import FastAPI # type: ignore[import-not-found]
from pydantic import BaseModel  # type: ignore[import-not-found]
import mysql.connector  # type: ignore[import-not-found]
app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to Task 2 API",
        "result": "Everything is working fine"
    }

# Database connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="IMCC"
)

print("Database connected successfully")

# Accept user input from VS Code terminal
id = int(input("Enter Student ID: "))
name = input("Enter Student Name: ")
email = input("Enter Student Email: ")
course = input("Enter Student Course: ")

cursor = connection.cursor()

# SQL Insert Query
query = """
INSERT INTO students (id, name, email, course)
VALUES (%s, %s, %s, %s)
"""

# Store input values
values = (id, name, email, course)

# Execute query
cursor.execute(query, values)

# Save changes
connection.commit()

# Print inserted values
print("\nStudent inserted successfully!")
print("Inserted Student Details:")
print("ID:", id)
print("Name:", name)
print("Email:", email)
print("Course:", course)

cursor.close()
connection.close()


