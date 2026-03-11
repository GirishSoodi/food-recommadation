import pandas as pd
import numpy as np

# Load restaurant IDs
restaurants = pd.read_csv("data/restaurant_ids.csv")

restaurant_ids = restaurants["restaurant_id"].values

# Generate interactions
n = 10000

orders = pd.DataFrame({
    "user_id": np.random.randint(1, 1000, n),
    "restaurant_id": np.random.choice(restaurant_ids, n),
    "rating": np.random.randint(1, 6, n)
})

orders.to_csv("data/orders.csv", index=False)

print("orders.csv generated successfully")