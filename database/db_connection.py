import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="employee_db"
    )


if __name__ == "__main__":
    conn = get_connection()

    if conn.is_connected():
        print("Connected Successfully!")

    conn.close()