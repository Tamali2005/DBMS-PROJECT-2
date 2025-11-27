# import mysql.connector
# from mysql.connector import Error

# def get_db_connection():
#     """
#     Create and return a MySQL database connection
#     """
#     try:
#         connection = mysql.connector.connect(
#             host='localhost',        # Change if your MySQL is on different host
#             database='complaint_db', # Database name
#             user='root',            # Your MySQL username
#             password='Tamali@2005' # Your MySQL password (CHANGE THIS!)
#         )
        
#         if connection.is_connected():
#             return connection
            
#     except Error as e:
#         print(f"Error connecting to MySQL: {e}")
#         return None

# def test_connection():
#     """
#     Test database connection
#     """
#     conn = get_db_connection()
#     if conn:
#         print("✅ Database connection successful!")
#         conn.close()
#         return True
#     else:
#         print("❌ Database connection failed!")
#         return False

# if __name__ == '__main__':
#     test_connection()


import mysql.connector
from mysql.connector import Error

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='complaint_db',
            user='root',
            password='Tamali@2005'  # ← Change this!
        )
        
        if connection.is_connected():
            return connection
            
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def test_connection():
    conn = get_db_connection()
    if conn:
        print("✅ Database connection successful!")
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"Tables: {tables}")
        conn.close()
        return True
    else:
        print("❌ Database connection failed!")
        return False

if __name__ == '__main__':
    test_connection()