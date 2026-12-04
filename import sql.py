
'''
import mysql.connector

# Connect to database
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mungekar@6021",
    database="college"
)

print("Database Connected Successfully!")

mycursor = mydb.cursor()

# Create table
mycursor.execute("""
CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    city VARCHAR(50)
)
""")

print("Table Created Successfully!")

mycursor.close()
mydb.close()


import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mungekar@6021",
    database="college"
)

mycursor = mydb.cursor()

sql = "INSERT INTO students VALUES (%s, %s, %s, %s)"

values = [
    (1, "Sawari", 20, "Mumbai"),
    (2, "Siddhi", 21, "Pune"),
    (3, "Aryan", 20, "Navi Mumbai")
]

mycursor.executemany(sql, values)

mydb.commit()

print("Data Inserted Successfully!")

mycursor.close()
mydb.close()

'''
import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mungekar@6021",
    database="college"
)

mycursor = mydb.cursor()

mycursor.execute("DROP TABLE students")

print("Table Dropped Successfully!")

mydb.commit()

mycursor.close()
mydb.close()