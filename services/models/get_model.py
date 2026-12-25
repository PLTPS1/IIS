import mlflow
import mlflow.sklearn
import pickle
from pathlib import Path

import mlflow
import mlflow.sklearn
import pickle

from pathlib import Path


MLFLOW_TRACKING_URI = "http://127.0.0.1:5000"
RUN_ID = "a36e4da5e43a488fbf48f813798df970"

MODEL_PATH = Path(__file__).resolve().parent / "model.pkl"


def get_model():

    mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)

    model_uri = f"runs:/{RUN_ID}/model"

    print("Загрузка модели из MLflow...")

    model = mlflow.sklearn.load_model(model_uri)

    print("Модель успешно загружена")
    print(model)

    with open(MODEL_PATH, "wb") as file:
        pickle.dump(model, file)

    print(f"Модель сохранена в {MODEL_PATH}")
          
    print(model.named_steps.keys())
    print(model.feature_names_in_)



if __name__ == "__main__":
    get_model()
