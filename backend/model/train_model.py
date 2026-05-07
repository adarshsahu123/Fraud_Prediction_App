# This file is to preprocess and train the machine learning model

from data.load_data import load_data
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# df = load_data()

# print(df.isnull().sum())
# print("file is running")

def train_model(df):
    """Train a machine learning model on the provided DataFrame."""

    # split data between input data and output data
    X = df.drop(["is_fraud", "timestamp", "user_id"], axis=1)
    y = df["is_fraud"]

    # Identify categorical data and numerical data
    categorical_col = X.select_dtypes(include=["object","category"]).columns
    numerical_col = X.select_dtypes(include=["number"]).columns

    # Create Pipeline for cleaning numerical data
    num_pipeline = Pipeline(
        steps= [
            ("imputer", SimpleImputer(strategy= "median")),
            ("scaler", StandardScaler())
        ]
    )

    # Create Pipeline for cleaning categorical data
    cat_pipeline = Pipeline(
        steps=[
            ("imputer",SimpleImputer(strategy= "most_frequent")),
            ("encoding",OneHotEncoder(handle_unknown="ignore"))
        ]
    )

    # combine using column transformer
    preprocessor = ColumnTransformer(
        transformers=[
            ("num",num_pipeline,numerical_col),
            ("cat",cat_pipeline,categorical_col)
        ]
    )

    # Split Data
    
    X_train , X_test , y_train , y_test = train_test_split(X,y,test_size=0.2,random_state=1)

    # Combine preprocessing and model
    model_pipeline = Pipeline(
        steps=[
            ("preprocessing",preprocessor),
            ("model",RandomForestClassifier())
        ]
    )

    # Train Model

    model_pipeline.fit(X_train,y_train)

    return model_pipeline