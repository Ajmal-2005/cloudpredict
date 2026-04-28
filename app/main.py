from fastapi import FastAPI
from app.model import predict_next

app = FastAPI()

@app.get("/")
def home():
    return {"message": "CloudPredict API is running"}

@app.get("/predict")
def get_prediction():
    prediction = predict_next()
    return {"predicted_call_volume": prediction}