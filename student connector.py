
import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    # Database Connection
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mungekar@6021",
        database="students"
    )

    if connection.is_connected():
        print("Database Connected Successfully!")

        cursor = connection.cursor()

        # 1. INSERT OPERATION
        cursor.execute("""
        INSERT INTO Departments (dept_id, dept_name)
        VALUES (6, 'Testing')
        ON DUPLICATE KEY UPDATE dept_name = 'Testing'
        """)

        connection.commit()
        print("Data Inserted Successfully!")

        # 2. UPDATE OPERATION
        cursor.execute("""
        UPDATE Departments
        SET dept_name = 'Quality Assurance'
        WHERE dept_id = 6
        """)
        connection.commit()
        print("Data Updated Successfully!")

        # 3. DELETE OPERATION
        cursor.execute("""
        DELETE FROM Departments
        WHERE dept_id = 6
        """)
        connection.commit()
        print("Data Deleted Successfully!")


        # 4. insert multiple records    
        cursor.executemany("""
        INSERT INTO Departments (dept_id, dept_name)
        VALUES (%s, %s)
        """, [(7, 'HR'), (8, 'Finance'), (9, 'IT')])
        connection.commit()
        print("Multiple Records Inserted Successfully!")

        # 5. FETCH ALL OPERATION
        cursor.execute("SELECT * FROM Departments")
        records = cursor.fetchall()
        print("All Departments:")
        for row in records:
                    print(row)

        # 6. order by operation
        cursor.execute("SELECT * FROM Departments ORDER BY dept_name ASC")
        records = cursor.fetchall()
        print("Departments Ordered by Name:")
        for row in records:
                    print(row)

        # 7. group by operation
        cursor.execute("SELECT dept_name, COUNT(*) FROM Departments GROUP BY dept_name")
        records = cursor.fetchall()
        print("Departments Grouped by Name:")
        for row in records:
                    print(row)         
        
except Error as e:
    print("Error occurred:", e)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()

    print("\nDatabase Connection Closed!")        
