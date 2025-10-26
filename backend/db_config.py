import mysql.connector
from flask import current_app

# Function to establish a connection to the MySQL database
def get_db_connection():
    conn = mysql.connector.connect(
        host='localhost',              # Database host
        user='root',                   # Database username (use your own if different)
        password='meraevanji@58',       # Database password (use your own)
        database='PassportSystem'      # Database name (replace with your own database)
    )
    return conn

# You can use this function in your app.py file like:
# conn = get_db_connection()
# cursor = conn.cursor(dictionary=True)  # For using column names as dictionary keys
