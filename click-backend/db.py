# Module Imports
import mariadb
import sys

# Connect to MariaDB Platform
def get_connection():
    try:
        conn = mariadb.connect(
            user="root",
            password="myDB@123",
            host="localhost",
            port=3306,
            database="click"

        )
        return conn
    except mariadb.Error as e:
        print(f"Error connecting to MariaDB Platform: {e}")
        sys.exit(1)

# Get Cursor
# cur = conn.cursor()