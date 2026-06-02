import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # change if you have password
        database="expense_db"

        
    )