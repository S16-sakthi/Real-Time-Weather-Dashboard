from weather import get_forecast
import pandas as pd

def forecast_dataframe(city):
    data = get_forecast(city)

    if not data:
        return None

    forecast = []

    for item in data["list"]:
        forecast.append({
            "Date": item["dt_txt"],
            "Temperature (°C)": item["main"]["temp"],
            "Humidity (%)": item["main"]["humidity"],
            "Weather": item["weather"][0]["main"]
        })

    return pd.DataFrame(forecast)

