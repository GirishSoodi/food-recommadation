from pyspark.sql import SparkSession

# Start Spark session
spark = SparkSession.builder \
    .appName("FoodRecommendation") \
    .getOrCreate()

# Load dataset
df = spark.read.csv(
    "data/orders.csv",
    header=True,
    inferSchema=True
)

# Show dataset
df.show()

# Select important columns
user_restaurant = df.select(
    "user_id",
    "restaurant_id",
    "rating"
)

user_restaurant.show()

# Convert to Pandas
pandas_df = user_restaurant.toPandas()

print(pandas_df.head())

# SAVE processed dataset
pandas_df.to_csv("data/processed_orders.csv", index=False)

print("processed_orders.csv saved successfully")