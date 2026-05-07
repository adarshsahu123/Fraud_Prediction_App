"""
The purpose of this file to load data from data.load_data file and load trained model from model.train_model file and save it into file .pkl fromate
"""

import joblib
from data.load_data import load_data
from model.train_model import train_model

def train_and_save():
    """ Load data , Train Model and save it into file pkl form"""

    # Load the data 
    df = load_data()

    # Train Model 
    model = train_model(df)

    # save the trained model into file

    joblib.dump(model, "random_forest_model.pkl")
    print("model saved to random_forest_model.pkl")


if __name__ == '__main__':
    train_and_save()