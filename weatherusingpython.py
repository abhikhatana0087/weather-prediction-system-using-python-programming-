# weather_app.py

from flask import Flask, request
import requests
import webbrowser
import threading

app = Flask(__name__)

API_KEY = "acc0f0ccabdd46edb9f154113260604"

# 🌐 Home Page
@app.route("/", methods=["GET", "POST"])
def home():
    html = """
    <html>
    <head>
        <title>Weather App</title>
        <style>
            body {
                font-family: Arial;
                text-align: center;
                background: linear-gradient(to right, #36d1dc, #5b86e5);
                color: white;
                padding-top: 50px;
            }
            input {
                padding: 10px;
                width: 200px;
            }
            button {
                padding: 10px;
                background: white;
                border: none;
                cursor: pointer;
            }
            .box {
                margin-top: 20px;
                background: rgba(255,255,255,0.2);
                padding: 20px;
                display: inline-block;
                border-radius: 10px;
            }
        </style>
    </head>
    <body>
        <h1>🌤 Weather App</h1>
        <form method="POST">
            <input type="text" name="city" placeholder="Enter city" required>
            <button type="submit">Check</button>
        </form>
    """

    if request.method == "POST":
        city = request.form["city"]

        url = f"http://api.weatherapi.com/v1/forecast.json?key={API_KEY}&q={city}&days=3&aqi=yes"
        res = requests.get(url).json()

        if "error" in res:
            html += "<p>❌ City not found</p>"
        else:
            current = res["current"]
            location = res["location"]

            html += f"""
            <div class="box">
                <h2>{location['name']}, {location['country']}</h2>
                <p>🌡 Temp: {current['temp_c']}°C</p>
                <p>🌥 Condition: {current['condition']['text']}</p>
                <p>💨 Wind: {current['wind_kph']} kph</p>
                <p>🌫 AQI (PM2.5): {current['air_quality']['pm2_5']}</p>

                <h3>📅 3-Day Forecast</h3>
            """

            for day in res["forecast"]["forecastday"]:
                html += f"""
                <p>
                📆 {day['date']} <br>
                🌡 Max: {day['day']['maxtemp_c']}°C |
                ❄ Min: {day['day']['mintemp_c']}°C <br>
                🌥 {day['day']['condition']['text']}
                </p>
                """

            html += "</div>"

    html += "</body></html>"
    return html


# 🔥 Auto open browser
def open_browser():
    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":
    threading.Timer(1, open_browser).start()
    app.run(debug=True)
    