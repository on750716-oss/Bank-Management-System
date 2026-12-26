import mysql.connector as connector

def connect():
    return connector.connect(
        host = "localhost",
        user = "root",
        password = "12345678",
        database = "bank_system"
    )
