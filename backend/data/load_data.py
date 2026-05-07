# This file is for load data from the various sources 

import os

import pandas as pd


# Write a function to load a data 

def load_data():
    """ Load the dataset and returns to a pandas Dataframe """

    # for best way 
    file_path = os.path.join("data","fraud_detection.csv")

    # df = pd.read_csv("data/fraud_detection.csv")

    print(file_path)

    df = pd.read_csv(file_path)  # This is working 

    # print(df.head())

    return df

# load_data()

