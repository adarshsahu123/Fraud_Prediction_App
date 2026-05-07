"""
This file is to create a streamlit application for frontend
"""

import streamlit as st
import pandas as pd
import requests 

st.title("Fraud Detection App")

# Input data
device = st.selectbox(
    "Device",
    options=["Mobile", "Desktop", "Tablet"]
)

country = st.selectbox(
    "Country",
    options=["India", "USA", "UK", "Germany"]
)

browser = st.selectbox(
    "Browser",
    options=["Chrome", "Firefox", "Safari", "Edge"]
)

session_duration = st.number_input(
    "Session Duration",
    min_value=1.0
)

pages_visited = st.number_input(
    "Pages Visited",
    min_value=1
)

click_rate = st.number_input(
    "Click Rate",
    min_value=0.0,
    max_value=1.0
)

if st.button("Detect Fraud"):
    input_data = {
        "device" : device,
        "country" : country,
        "browser" : browser,
        "session_duration" : session_duration,
        "pages_visited" : pages_visited,
        "click_rate" : click_rate
    }

    response = requests.post("http://127.0.0.1:5000/predict",json=input_data)

    # if response.status_code == 200:
    prediction = response.json().get("prediction")
        # st.success(f"Fraud Predicted is : {prediction}")
    if prediction == 1:
        st.error("Fraud Detected")
    else:
        st.success("Fraud Not found")