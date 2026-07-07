from pathlib import Path
import joblib

BASE_DIR = Path(__file__).resolve().parents[3]
MODEL_PATH = BASE_DIR / "model" / "crop_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_crop(data):
    features = [[
        data.N,
        data.P,
        data.K,
        data.temperature,
        data.humidity,
        data.ph,
        data.rainfall
    ]]

    prediction = model.predict(features)

    return prediction[0]