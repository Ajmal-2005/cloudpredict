import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import pickle

df = pd.read_csv("data/call_data.csv")

model = ARIMA(df['calls'], order=(5,1,0))
model_fit = model.fit()

with open("model/arima_model.pkl", "wb") as f:
    pickle.dump(model_fit, f)

print("Model trained and saved!")