# Fraud Detection Project

A machine learning application to detect fraudulent transactions using a trained model with a Flask backend and Streamlit frontend.

## Project Structure

```
fraud-detection/
├── backend/              # Flask API server
│   ├── app.py           # Main Flask app
│   ├── train_and_save.py # Model training script
│   ├── requirements.txt  # Backend dependencies
│   ├── data/
│   │   ├── fraud_detection.csv  # Training dataset
│   │   └── load_data.py         # Data loading utility
│   └── model/
│       └── train_model.py       # Model training logic
├── frontend/            # Streamlit web interface
│   ├── app.py          # Streamlit app
│   └── requirements.txt # Frontend dependencies
└── my_env/             # Python virtual environment
```

## Setup

1. **Activate the virtual environment:**

   ```bash
   my_env\Scripts\activate
   ```

2. **Install backend dependencies:**

   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Install frontend dependencies:**
   ```bash
   cd frontend
   pip install -r requirements.txt
   ```

## Running the Application

1. **Train the model (first time only):**

   ```bash
   cd backend
   python train_and_save.py
   ```

2. **Start the Flask backend:**

   ```bash
   cd backend
   python app.py
   ```

3. **Start the Streamlit frontend (in a new terminal):**
   ```bash
   cd frontend
   streamlit run app.py
   ```

The frontend will open in your browser and can interact with the backend API to make fraud detection predictions.

## Technologies Used

- **Backend:** Flask, scikit-learn, pandas
- **Frontend:** Streamlit
- **Machine Learning:** scikit-learn, joblib
- **Data Processing:** pandas, seaborn
