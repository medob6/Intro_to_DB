import os

import mysql.connector


def required_setting(name):
    value = os.environ.get(name)
    if not value:
        raise SystemExit(f"Set {name} in your local environment before running this script.")
    return value


mydb = mysql.connector.connect(
    host=os.environ.get("MYSQL_HOST", "127.0.0.1"),
    user=required_setting("MYSQL_USER"),
    password=required_setting("MYSQL_PASSWORD"),
)

cursor = mydb.cursor()
try:
    cursor.execute("CREATE DATABASE IF NOT EXISTS alx_book_store")
    print("Database 'alx_book_store' created successfully!")
except mysql.connector.Error as err:
    print(f"failed to conect to DB : {err}")

cursor.close() # the order of closing this is important
mydb.close()

