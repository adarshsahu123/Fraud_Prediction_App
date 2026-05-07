from flask import Flask , request,jsonify

import joblib
import pandas as pd

app = Flask(__name__)

# load the trained model
model = joblib.load("random_forest_model.pkl")

@app.route("/predict", methods = ["POST"])

def predict():
    """ MAKE A PREDICTION USING TRAINED MODEL"""
    
    data = request.json

    input_df = pd.DataFrame([
        {
            "device": data["device"],
            "country": data["country"],
            "browser": data["browser"],
            "session_duration": data["session_duration"],
            "pages_visited": data["pages_visited"],
            "click_rate": data["click_rate"]
        }
    ])

    prediction = model.predict(input_df)[0]
    return jsonify({"prediction": int(prediction)})

if __name__ == "__main__":
    app.run(debug=True)