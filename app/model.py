import pickle
import os

# Load model safely
model_path = os.path.join(os.path.dirname(__file__), "..", "model", "arima_model.pkl")
model = pickle.load(open(model_path, "rb"))

def predict_next():
    try:
        forecast = model.forecast(steps=1)

        # Convert safely
        value = forecast.iloc[0]

        return float(value)

    except Exception as e:
        return {"error": str(e)}