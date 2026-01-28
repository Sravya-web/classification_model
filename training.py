"""
This module trains a random forest classifier on a CSV dataset
and saves the trained model using joblib.
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib


def train_model(file_path: str = "data.csv", model_path: str = "model.joblib"):
    """
    Train a random forest classifier on the provided dataset and save the model.

    Args:
        file_path (str): Path to the CSV file containing the dataset.
        model_path (str): Path where the trained model will be saved.

    Returns:
        None
    """
    # Load dataset
    data = pd.read_csv(file_path)
    features = data.drop("target", axis=1)
    target = data["target"]

    # Split dataset into training and testing sets
    features_train, _, target_train, _ = train_test_split(
        features, target, test_size=0.2, random_state=42
    )

    # Train RandomForest model
    model = RandomForestClassifier(random_state=42)
    model.fit(features_train, target_train)

    # Save the trained model
    joblib.dump(model, model_path)
    print(f"✅ Model trained and saved as {model_path}")


if __name__ == "__main__":
    train_model()




