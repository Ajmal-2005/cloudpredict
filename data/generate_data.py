import pandas as pd
import numpy as np

date_range = pd.date_range(start="2024-01-01", periods=1000, freq="H")

np.random.seed(42)

calls = []
for i in range(len(date_range)):
    hour = date_range[i].hour

    if 9 <= hour <= 12:
        base = 120
    elif 17 <= hour <= 21:
        base = 150
    elif 0 <= hour <= 6:
        base = 40
    else:
        base = 80

    noise = np.random.normal(0, 10)
    calls.append(max(10, int(base + noise)))

df = pd.DataFrame({
    "timestamp": date_range,
    "calls": calls
})

df.to_csv("data/call_data.csv", index=False)

print("Dataset created successfully!")