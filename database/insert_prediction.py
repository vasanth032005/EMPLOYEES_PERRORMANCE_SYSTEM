import mysql.connector

def save_employee(
    name,
    experience,
    projects,
    attendance,
    training,
    predicted_score
):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="employee_db"
    )

    cursor = conn.cursor()

    query = """
    INSERT INTO employees
    (
        employee_name,
        experience,
        projects_completed,
        attendance,
        training_hours,
        predicted_score
    )
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        name,
        experience,
        projects,
        attendance,
        training,
        predicted_score
    )

    cursor.execute(query, values)

    conn.commit()

    print("Employee Saved Successfully")

    cursor.close()
    conn.close()