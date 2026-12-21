
import mysql.connector as c

print("I am in MYSQL")

con = c.connect(
    host="localhost",
    user="root",
    password="Root123"
)

cur = con.cursor()

# Create database
cur.execute("CREATE DATABASE IF NOT EXISTS july_augpython")

# Select database
cur.execute("USE july_augpython")

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS Emp1 (
    eid INT,
    name VARCHAR(20)
)
""")

# Insert records
q = "INSERT INTO Emp1 (eid, name) VALUES (%s, %s)"

value = [(11, "Harman"), (2, "Smriti")]

cur.executemany(q, value)

con.commit()

print(cur.rowcount, "TS Affected")

# Display records
q = "SELECT * FROM Emp1"

cur.execute(q)

d = cur.fetchall()

for i in d:
    print(i)

cur.close()
con.close()
