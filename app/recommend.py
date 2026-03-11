import pandas as pd
import numpy as np
import tensorflow as tf
import pickle

# load datasets
orders = pd.read_csv("data/processed_orders.csv")
restaurants = pd.read_csv("data/restaurants.csv")

# load model
model = tf.keras.models.load_model("models/recommendation_model")

# load mappings
user_map = pickle.load(open("models/user_map.pkl","rb"))
restaurant_map = pickle.load(open("models/restaurant_map.pkl","rb"))

# reverse mapping
reverse_restaurant_map = {v:k for k,v in restaurant_map.items()}

# choose user
user_id = list(user_map.keys())[0]
user_encoded = user_map[user_id]

restaurant_encoded = np.array(list(restaurant_map.values()))
user_array = np.full(len(restaurant_encoded), user_encoded)

# predict
predictions = model.predict([user_array, restaurant_encoded], verbose=0)

results = sorted(
    zip(restaurant_encoded, predictions.flatten()),
    key=lambda x: x[1],
    reverse=True
)

print("\nTop Restaurant Recommendations\n")

recommendations = []

for r in results[:5]:

    real_id = reverse_restaurant_map[r[0]]

    name = restaurants.loc[
        restaurants["restaurant_id"] == real_id,
        "restaurant_name"
    ].values

    if len(name) > 0:
        restaurant_name = name[0]
        score = float(r[1])

        print(restaurant_name)

        recommendations.append({
            "restaurant_id": real_id,
            "restaurant_name": restaurant_name,
            "score": score
        })

# save recommendations
rec_df = pd.DataFrame(recommendations)
rec_df.to_csv("data/recommendations.csv", index=False)

print("\nSaved to data/recommendations.csv")