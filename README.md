# Delivery Time Estimator 🚚

## Project Overview

The **Delivery Time Estimator** is a machine learning project designed to predict the estimated time required to deliver a food order. It uses information about the delivery, restaurant, customer location, traffic, weather conditions, and delivery person to estimate how long an order will take to arrive.

The project uses a Random Forest Regression model and a Streamlit web application to make delivery time predictions through a simple and interactive interface.

## Objectives

- To develop a machine learning model that predicts food delivery time.
- To identify factors that influence delivery duration.
- To apply data preprocessing and machine learning techniques to a real-world dataset.
- To create a user-friendly web application for making delivery time predictions.

## Technologies Used

- **Python** – Main programming language.
- **Pandas** – Data manipulation and analysis.
- **NumPy** – Numerical operations.
- **Scikit-learn** – Machine learning and model training.
- **Joblib** – Saving and loading the trained model.
- **Streamlit** – Building the interactive web application.

## Dataset

The project uses a food delivery dataset containing information such as:

- Delivery person's age and ratings.
- Restaurant and delivery location coordinates.
- Weather conditions.
- Road traffic density.
- Vehicle condition and type.
- Type of food order.
- Festival information.
- Distance travelled.
- Actual delivery time.

The dataset was cleaned and prepared before being used to train the machine learning model.

## Machine Learning Model

A **Random Forest Regressor** was used to predict delivery time.

The model uses numerical and categorical features. Missing numerical values are handled using median imputation, while missing categorical values are handled using the most frequent value. Categorical variables are converted using One-Hot Encoding.

The dataset is divided into training and testing sets to evaluate the model's performance.

## Features of the Application

Users can enter the following information:

- Delivery distance.
- Delivery person's age.
- Delivery person's rating.
- Number of deliveries.
- Vehicle condition.
- Weather conditions.
- Road traffic density.
- Type of order.
- Type of vehicle.
- Festival status.
- City type.

After entering the information, the application uses the trained model to generate an estimated delivery time in minutes.

## Project Structure

```text
Delivery_Time_Estimator/
│
├── app.py
├── train_model.py
├── delivery_model.pkl
├── requirements.txt
├── README.md
│
├── data/
│   └── zomato_cleaned.csv
│
└── assets/
