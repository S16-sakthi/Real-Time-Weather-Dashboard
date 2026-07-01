import streamlit as st
from weather import get_current_weather
from datetime import datetime
from forecast import forecast_dataframe
import plotly.express as px
st.set_page_config(
    page_title = "Real-Time Weather App Dashboard",
    page_icon="☁️",
    layout="wide",)
st.title("🌦️ Real-Time Weather Dashboard")
st.write("Get live weather information for any city.")
city = st.text_input("🏙️ Enter City Name", placeholder="Example: Coimbatore")
if st.button("🔍 Get Weather"):

            if city.strip() == "":
                st.warning("Please enter a city name.")
            else:
                data = get_current_weather(city)

                if data:

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric("🌡 Temperature", f"{data['main']['temp']} °C")

                    with col2:
                        st.metric("💧 Humidity", f"{data['main']['humidity']} %")

                    with col3:
                        st.metric("🌬 Wind Speed", f"{data['wind']['speed']} m/s")

                    st.divider()

                    st.subheader("Weather Details")

                    left, right = st.columns(2)

                    with left:
                        st.write(f"**Condition:** {data['weather'][0]['description'].title()}")
                        st.write(f"**Feels Like:** {data['main']['feels_like']} °C")
                        st.write(f"**Pressure:** {data['main']['pressure']} hPa")

                    with right:
                        st.write(f"**Visibility:** {data['visibility'] / 1000} km")
                        st.write(f"**Country:** {data['sys']['country']}")
                        st.write(f"**City:** {data['name']}")

                    icon = data["weather"][0]["icon"]

                    st.image(
                        f"https://openweathermap.org/img/wn/{icon}@4x.png",
                        width=150
                    )

                    st.divider()

                    st.subheader("📅 5-Day Weather Forecast")

                    forecast_df = forecast_dataframe(city)

                    if forecast_df is not None:
                        st.dataframe(forecast_df, use_container_width=True)

                        fig = px.line(
                            forecast_df,
                            x="Date",
                            y="Temperature (°C)",
                            title="Temperature Forecast"
                        )

                        st.plotly_chart(fig, use_container_width=True)

                        sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p")
                        sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p")

                        st.write(f"**🌅 Sunrise:** {sunrise}")
                        st.write(f"**🌇 Sunset:** {sunset}")

                        st.write(f"**Condition:** {data['weather'][0]['description'].title()}")
                        st.write(f"**Feels Like:** {data['main']['feels_like']} °C")
                        st.write(f"**Pressure:** {data['main']['pressure']} hPa")

                        sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p")
                        sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p")

                        st.write(f"**🌅 Sunrise:** {sunrise}")
                        st.write(f"**🌇 Sunset:** {sunset}")

                else:
                    st.error("❌ City not found. Please try again.")


