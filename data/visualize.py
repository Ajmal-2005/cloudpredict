import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/call_data.csv")

plt.plot(df['calls'])
plt.title("Call Volume Over Time")
plt.xlabel("Time Index")
plt.ylabel("Number of Calls")
plt.show()