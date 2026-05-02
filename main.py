import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("weather.csv")
data['Month'] = pd.to_datetime(data['Month'], format='%b')
plt.figure()
plt.plot(data['Month'], data['High'], marker='o', label='High Temp')
plt.plot(data['Month'], data['Low'], marker='o', label='Low Temp')
plt.title("Weather Trend (Monthly)")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.show()