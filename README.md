# 🍽️ Food Recommendation System

![Python](https://img.shields.io/badge/Python-3.10-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-DeepLearning-orange)
![Spark](https://img.shields.io/badge/Apache%20Spark-BigData-red)
![MySQL](https://img.shields.io/badge/MySQL-Database-blue)

An end-to-end **machine learning recommendation system** that suggests restaurants to users based on historical ratings and preferences.

This project demonstrates a **production-style ML pipeline** combining:

- SQL data storage
- Big data preprocessing with Apache Spark
- Neural Collaborative Filtering using TensorFlow

Similar recommendation architectures are used by **Swiggy, Zomato, Netflix, and Amazon**.

---

# 🚀 Project Demo

Example output:

```
Top Restaurant Recommendations

1. Domino's Pizza
2. Burger King
3. Biryani Palace
4. Shawarma Hub
5. Pasta House
```

The model predicts restaurants a user is likely to enjoy based on learned preferences.

---

# 🧠 Recommendation Algorithm

The system uses **Neural Collaborative Filtering (NCF)**.

Model Architecture:

```
User ID → User Embedding (50 dimensions)
                           \
                            Dot Product → Predicted Rating
                           /
Restaurant ID → Restaurant Embedding (50 dimensions)
```

Mathematical representation:

Score(u,r) = Uu · Vr

Where:

- Uu = user embedding vector
- Vr = restaurant embedding vector

Higher score → higher recommendation rank.

---

# ⚙️ System Architecture

```
Zomato Dataset
      ↓
MySQL Database
      ↓
Synthetic User Orders
      ↓
Apache Spark Processing
      ↓
TensorFlow Neural Collaborative Filtering
      ↓
Restaurant Recommendation Engine
```

This architecture mirrors **real-world recommendation systems** used by companies like Netflix, Amazon, and Swiggy.

---

# 📂 Project Structure

```
food-recommendation-system
│
├── data
│   ├── orders.csv
│   ├── processed_orders.csv
│   └── restaurants.csv
│
├── database
│   └── schema.sql
│
├── spark_processing
│   └── preprocess.py
│
├── models
│   └── recommendation_model.py
│
├── app
│   └── recommend.py
│
└── README.md
```

---

# 🗄 Database Setup

SQL table storing user-restaurant interactions.

```sql
CREATE TABLE orders (
    user_id INT,
    restaurant_id INT,
    rating FLOAT
);
```

Example query:

```sql
SELECT user_id, restaurant_id, rating
FROM orders
WHERE rating >= 4;
```

---

# ⚡ Data Processing with Spark

Apache Spark processes large datasets efficiently.

Example:

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("FoodRecommendation") \
    .getOrCreate()

df = spark.read.csv("data/orders.csv", header=True, inferSchema=True)

df.show()
```

---

# 🤖 Machine Learning Model

Implemented using **TensorFlow Neural Collaborative Filtering**.

```python
user_embedding = layers.Embedding(num_users, 50)
restaurant_embedding = layers.Embedding(num_restaurants, 50)

dot_product = layers.Dot(axes=2)([user_embedding, restaurant_embedding])
output = layers.Flatten()(dot_product)
```

Training:

```
Epoch 1/5
Epoch 2/5
Epoch 3/5
Epoch 4/5
Epoch 5/5
```

---

# 📊 Example Recommendation

```
Top Restaurant Recommendations

1. Domino's Pizza
2. Burger King
3. Biryani Palace
4. Shawarma Hub
5. Pasta House
```

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|--------|
| Python | Core programming language |
| MySQL | Data storage |
| Apache Spark | Large-scale data processing |
| TensorFlow | Deep learning recommendation model |
| Pandas | Data manipulation |
| NumPy | Numerical computing |

---

# 🎯 Skills Demonstrated

This project demonstrates:

- Recommendation Systems
- Neural Collaborative Filtering
- Embedding-based Matrix Factorization
- SQL Data Engineering
- Apache Spark Big Data Processing
- End-to-End Machine Learning Pipeline Design

---

# 📈 Future Improvements

Possible extensions:

- Add **FastAPI recommendation API**
- Deploy model using **Docker**
- Implement **real-time recommendations**
- Use **deep neural collaborative filtering**
- Add **user behavior features**

---

# 👨‍💻 Author

Your Name  

Machine Learning | Data Science | Recommendation Systems

---

⭐ If you find this project useful, consider starring the repository.
