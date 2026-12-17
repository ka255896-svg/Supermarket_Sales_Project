
import mysql.connector

def connect_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="supermarket_db"
    )

    return connection

try:
    db = connect_db()

    if db.is_connected():
        print("Successfully connected to MySQL database!")

    db.close()

except mysql.connector.Error as error:
    print("Database connection failed:", error)
