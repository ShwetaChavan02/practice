import mysql.connector  # pyright: ignore[reportMissingImports]

connection = mysql.connector.connect(
    host="localhost",
    database="IMCC"
)

print("Database connected successfully")

cursor = connection.cursor()
query = """
INSERT INTO students (id,name, email, course) 
VALUES (%s, %s, %s, %s)
"""
values = ("1", "Rahul", "rahul@example.com", "MCA")
cursor.execute(query, values)
connection.commit()
print("Student inserted successfully")