import mysql.connector
import pandas as pd

# connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="food_recommendation"
)

# SQL query
query = """
SELECT restaurant_id, restaurant_name
FROM restaurants
"""

# load into pandas
df = pd.read_sql(query, conn)

# save CSV
df.to_csv("data/restaurants.csv", index=False)

print("restaurants.csv generated successfully")

conn.close()