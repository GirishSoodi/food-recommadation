import pandas as pd
import tensorflow as tf
from tensorflow.keras import layers
import pickle

df = pd.read_csv("data/processed_orders.csv")

# create mappings
user_ids = df["user_id"].unique()
restaurant_ids = df["restaurant_id"].unique()

user_map = {id:i for i,id in enumerate(user_ids)}
restaurant_map = {id:i for i,id in enumerate(restaurant_ids)}

# convert ids
df["user_id"] = df["user_id"].map(user_map)
df["restaurant_id"] = df["restaurant_id"].map(restaurant_map)

num_users = len(user_ids)
num_restaurants = len(restaurant_ids)

# save mappings
pickle.dump(user_map, open("models/user_map.pkl","wb"))
pickle.dump(restaurant_map, open("models/restaurant_map.pkl","wb"))

# model
user_input = layers.Input(shape=(1,))
restaurant_input = layers.Input(shape=(1,))

user_embedding = layers.Embedding(num_users,50)(user_input)
restaurant_embedding = layers.Embedding(num_restaurants,50)(restaurant_input)

dot = layers.Dot(axes=2)([user_embedding,restaurant_embedding])
output = layers.Flatten()(dot)

model = tf.keras.Model([user_input,restaurant_input],output)

model.compile(
    optimizer="adam",
    loss="mse"
)

model.fit(
    [df.user_id,df.restaurant_id],
    df.rating,
    epochs=5,
    batch_size=64
)

model.save("models/recommendation_model")