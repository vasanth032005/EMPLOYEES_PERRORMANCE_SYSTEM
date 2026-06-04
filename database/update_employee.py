import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="employee_db"
)

cursor = conn.cursor()

query = """
UPDATE employees
SET attendance = %s
WHERE employee_id = %s
"""

cursor.execute(query, (95, 1))

conn.commit()

print("Employee Updated")

conn.close()