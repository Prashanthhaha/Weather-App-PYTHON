from flask import Flask, render_template, request
import requests
from datetime import datetime

app = Flask(__name__)

API_KEY = "d94989555026299a32ed6c9d70d2c3d6"  
BASE_URL_CURRENT = "https://api.openweathermap.org/data/2.5/weather"
BASE_URL_FORECAST = "https://api.openweathermap.org/data/2.5/forecast"

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    forecast_data = None
    error_message = None

    if request.method == "POST":
        city = request.form.get("city")

        
        current_params = {"q": city, "appid": API_KEY, "units": "metric"}
        current_res = requests.get(BASE_URL_CURRENT, params=current_params)

        if current_res.status_code == 200:
            weather_data = current_res.json()

            
            forecast_params = {"q": city, "appid": API_KEY, "units": "metric"}
            forecast_res = requests.get(BASE_URL_FORECAST, params=forecast_params)

            if forecast_res.status_code == 200:
                forecast_json = forecast_res.json()
                forecast_data = []

                
                for entry in forecast_json["list"]:
                    if "12:00:00" in entry["dt_txt"]:
                        forecast_data.append({
                            "date": datetime.strptime(entry["dt_txt"], "%Y-%m-%d %H:%M:%S").strftime("%a, %d %b"),
                            "temp": round(entry["main"]["temp"], 1),
                            "description": entry["weather"][0]["description"].title(),
                            "icon": entry["weather"][0]["icon"]
                        })
            else:
                error_message = "Could not fetch forecast data."
        else:
            error_message = "City not found. Please try again."

    return render_template("index.html", weather=weather_data, forecast=forecast_data, error=error_message)

if __name__ == "__main__":
    app.run(debug=True)



