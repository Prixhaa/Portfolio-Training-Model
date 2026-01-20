import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="MySQL@Prisha2025",

    database="portfolio_manager"
)

if connection.is_connected():
    print("✅ Connected to MySQL successfully!")

    cursor = connection.cursor()
    cursor.execute("SHOW TABLES;")

    print("Tables in database:")
    for table in cursor.fetchall():
        print("-", table[0])

    connection.close()
