import mysql.connector

def crear_conexion():
    conn = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="rootpassword",
        database="citas"
    )

    return conn