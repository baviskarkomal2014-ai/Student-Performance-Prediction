import mysql.connector

def create_connection():
    conn = mysql.connector.connect(

        host="localhost",
        user="root",
        password="Your MySQL Password",
        database="Student_Performance_DB"
    )

    return conn

