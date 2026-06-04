import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="employee_db"
)

cursor = conn.cursor()

query = """
DELETE FROM employees
WHERE employee_id = %s
"""

cursor.execute(query, (1,))

conn.commit()

print("Employee Deleted")

conn.close()