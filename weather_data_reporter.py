import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = 'weather_data.csv'
try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")
    exit(1)

df.dropna(inplace=True)
df['Date'] = pd.to_datetime(df['Date'])
average_tmp= df['Temperature'].mean()
average_humidity = df['Humidity'].mean()
average_wind_speed = df['Wind Speed'].mean()
average_precipitation = df['Precipitation'].mean()

hottest_day = df.loc[df['Temperature'].idxmax()]
coldest_day = df.loc[df['Temperature'].idxmin()]
wettest_day = df.loc[df['Precipitation'].idxmax()]

df["Month"]=df["Date"].dt.to_period("M")
monthly_avg = df.groupby("Month")["Precipitation"].mean().reset_index()

# Line plot: Temperature trend over time
plt.figure(figsize=(10, 6))
sns.lineplot(x='Date', y='Temperature', data=df, marker='o')
plt.title('Temperature Trend Over Time')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Bar chart: Average monthly precipitation
monthly_avg.plot(x='Month', y='Precipitation', kind='bar', figsize=(10, 6))
plt.title('Average Monthly Precipitation')
plt.xlabel('Month')
plt.ylabel('Average Precipitation (mm)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Histogram: Temperature distribution
sns.histplot(df["Temperature"], bins=8, kde=True)
plt.title('Temperature Distribution')
plt.xlabel('Temperature (°C)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()


#display results:
print(f"\nAverage Temperature: {average_tmp:.2f}°C")
print(f"Average Humidity: {average_humidity:.2f}%")
print(f"Average Wind Speed: {average_wind_speed:.2f} km/h")
print(f"Average Precipitation: {average_precipitation:.2f} mm")
print(f"\nHottest Day:\n{hottest_day}")
print(f"\nColdest Day:\n{coldest_day}")
print(f"\nWettest Day:\n{wettest_day}")