-- Create database
CREATE DATABASE IF NOT EXISTS food_recommendation;

-- Use database
USE food_recommendation;

-- Table for storing restaurants
CREATE TABLE restaurants (
    restaurant_id INT PRIMARY KEY,
    restaurant_name VARCHAR(255),
    location VARCHAR(255),
    cuisines VARCHAR(255),
    average_cost_for_two INT,
    rating FLOAT,
    votes INT
);

-- Table for storing user orders / interactions
CREATE TABLE orders (
    user_id INT,
    restaurant_id INT,
    rating FLOAT,
    PRIMARY KEY (user_id, restaurant_id),
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
);