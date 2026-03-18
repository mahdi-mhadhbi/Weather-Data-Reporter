import pandas as pd

data = [
  {
    "Date": "2024-01-01",
    "Temperature": 18,
    "Humidity": 65,
    "Wind Speed": 12,
    "Precipitation": 0
  },
  {
    "Date": "2024-01-02",
    "Temperature": 20,
    "Humidity": 60,
    "Wind Speed": 10,
    "Precipitation": 2
  },
  {
    "Date": "2024-01-03",
    "Temperature": 17,
    "Humidity": 70,
    "Wind Speed": 15,
    "Precipitation": 5
  },
  {
    "Date": "2024-01-04",
    "Temperature": 22,
    "Humidity": 55,
    "Wind Speed": 8,
    "Precipitation": 0
  },
  {
    "Date": "2024-01-05",
    "Temperature": 19,
    "Humidity": 68,
    "Wind Speed": 11,
    "Precipitation": 1
  },
  {
    "Date": "2024-01-06",
    "Temperature": 16,
    "Humidity": 75,
    "Wind Speed": 20,
    "Precipitation": 8
  },
  {
    "Date": "2024-01-07",
    "Temperature": 21,
    "Humidity": 58,
    "Wind Speed": 9,
    "Precipitation": 0
  },
  {
    "Date": "2024-01-08",
    "Temperature": 23,
    "Humidity": 52,
    "Wind Speed": 7,
    "Precipitation": 0
  }
]
df = pd.DataFrame(data)
df.to_csv('weather_data.csv', index=False)