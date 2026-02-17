import pandas as pd
import mysql.connector

# connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="student_analytics"
)

cursor = connection.cursor()

# load cleaned data
df = pd.read_csv("output/cleaned_data.csv")

# insert data row by row
for _, row in df.iterrows():
    sql = """
    INSERT INTO students VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """
    values = tuple(row)
    cursor.execute(sql, values)

connection.commit()
cursor.close()
connection.close()

print("Data uploaded to MySQL successfully!")
