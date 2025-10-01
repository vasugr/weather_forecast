import streamlit as st
from weather import WeatherScraper
import json

with open('cities.json', 'r') as f:
    cities = json.load(f)

scraper = WeatherScraper('cities.json')

st.set_page_config(page_title="City Weather Dashboard", layout="centered")
st.title("🌤️ Weather Dashboard")

city_choice = st.selectbox("Select a city to view weather", list(cities.keys()))

if city_choice:
    coords = cities[city_choice]
    weather_info = scraper._get_weather(city_choice, coords['lat'], coords['lon'])
    forecast, cloud, temp_F, temp_C = weather_info

    emoji = "☀️"
    forecast_lower = forecast.lower()
    if "cloud" in forecast_lower:
        emoji = "☁️"
    elif "rain" in forecast_lower:
        emoji = "🌧️"
    elif "snow" in forecast_lower:
        emoji = "❄️"
    elif "storm" in forecast_lower:
        emoji = "⛈️"

    st.markdown(f"""
        <div style="
            padding: 20px; 
            border-radius: 15px; 
            background: linear-gradient(135deg, #89f7fe 0%, #66a6ff 100%);
            color: #000000;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.2);
        ">
            <h2 style="text-align:center;">{city_choice} {emoji}</h2>
            <p style="font-size:18px;"><b>Forecast:</b> {forecast}</p>
            <p style="font-size:18px;"><b>Clouds:</b> {cloud}</p>
            <p style="font-size:18px;"><b>Temperature:</b> {temp_F} | {temp_C}</p>
        </div>
    """, unsafe_allow_html=True)
