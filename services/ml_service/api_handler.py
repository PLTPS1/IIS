import pickle
import pandas as pd

from pathlib import Path


MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "model.pkl"


class FastAPIHandler:

    def __init__(self):
        with open(MODEL_PATH, "rb") as file:
            self.model = pickle.load(file)

    def predict(self, data: dict) -> float:
        X = pd.DataFrame([data])
        X = X[self.model.feature_names_in_]
        prediction = self.model.predict(X)
        return float(prediction[0])