import os
import requests
import pandas as pd
from dash import Dash, html, dcc, Input, Output, State
import plotly.graph_objects as go

API_KEY = os.getenv("OPENWEATHER_API_KEY")  # set this in environment
if not API_KEY:
    raise RuntimeError("Set OPENWEATHER_API_KEY environment variable")

app = Dash(__name__)
server = app.server

app.layout = html.Div([
    html.H2("Weather Dashboard (OpenWeatherMap)"),
    html.Div([
        dcc.Input(id="city-input", type="text",
                  placeholder="Enter city (e.g. Raipur)", value="Raipur"),
        html.Button("Get Weather", id="get-btn"),
    ], style={"marginBottom": 20}),
    html.Div(id="summary-cards",
             style={"display": "flex", "gap": "12px", "marginBottom": 20}),
    dcc.Graph(id="temp-graph"),       # Will show empty graphs or can be removed
    dcc.Graph(id="precip-graph"),
    dcc.Graph(id="humidity-graph"),
    html.Div(id="raw-json", style={"whiteSpace": "pre-wrap", "marginTop": 20})
])

def fetch_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={API_KEY}"
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    return r.json()

@app.callback(
    Output("summary-cards", "children"),
    Output("temp-graph", "figure"),
    Output("precip-graph", "figure"),
    Output("humidity-graph", "figure"),
    Output("raw-json", "children"),
    Input("get-btn", "n_clicks"),
    State("city-input", "value"),
    prevent_initial_call=False
)
def update(n_clicks, city):
    try:
        data = fetch_weather(city)
    except Exception as e:
        return [html.Div(f"Error: {e}")], go.Figure(), go.Figure(), go.Figure(), str(e)

    # Extract current weather data
    name = data.get("name")
    country = data.get("sys", {}).get("country", "")
    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind = data.get("wind", {}).get("speed")
    weather_desc = data.get("weather", [{}])[0].get("description", "")

    cards = [
        html.Div([html.H4("Location"), html.Div(f"{name}, {country}")],
                 style={"padding": "10px", "border": "1px solid #ddd"}),
        html.Div([html.H4("Temp (°C)"), html.Div(f"{temp}°C")],
                 style={"padding": "10px", "border": "1px solid #ddd"}),
        html.Div([html.H4("Feels like"), html.Div(f"{feels}°C")],
                 style={"padding": "10px", "border": "1px solid #ddd"}),
        html.Div([html.H4("Humidity"), html.Div(f"{humidity}%")],
                 style={"padding": "10px", "border": "1px solid #ddd"}),
        html.Div([html.H4("Wind (m/s)"), html.Div(f"{wind}")],
                 style={"padding": "10px", "border": "1px solid #ddd"}),
        html.Div([html.H4("Conditions"), html.Div(weather_desc)],
                 style={"padding": "10px", "border": "1px solid #ddd"}),
    ]

    # No hourly data available; return empty figures
    empty_fig = go.Figure()

    import json
    raw = json.dumps(data, indent=2)

    return cards, empty_fig, empty_fig, empty_fig, raw

if __name__ == "__main__":
    app.run(debug=True)
