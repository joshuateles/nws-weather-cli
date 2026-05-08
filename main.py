import requests


# --- API ---
def get_grid(latitude, longitude):
    url = f"https://api.weather.gov/points/{latitude},{longitude}"
    response = requests.get(url)
    return response.json()

def grab_grid_points(response):
    gridId = response["properties"]["gridId"]
    gridX = response["properties"]["gridX"]
    gridY = response["properties"]["gridY"]

    return gridId, gridX, gridY

def get_forecast(gridId, gridX, gridY):
    url = f"https://api.weather.gov/gridpoints/{gridId}/{gridX},{gridY}/forecast"
    response = requests.get(url)
    return response.json()

def forecast_wrapper(lat, lon):
    gridId, gridX, gridY = grab_grid_points(get_grid(lat, lon))
    return get_forecast(gridId, gridX, gridY), gridId




# --- Data Processing ---
def fetch_data(periods):
    days_of_week = {}
    for period in periods:
        if period["isDaytime"]:
            days_of_week[period["name"]] = {
                "temp": period["temperature"],
                "unit": period["temperatureUnit"],
                "forecast": period["shortForecast"]
            }
    return days_of_week

def find_avg_temp(periods, nightly=False):
    temperatures = []

    for period in periods:
        if period["isDaytime"] == (not nightly):
            temperatures.append(period["temperature"])

    count = len(temperatures)
    total = sum_temp(temperatures)
    avg = total / count

    return round(avg, 1)

def sum_temp(temperatures):
    result = 0
    for temp in temperatures:
        result += temp
    return result



# --- Interface ---
def ask_for_coords():
    lat = input("Insert latitude: (ex: 40.7608) \n")
    lon = input("Insert longitude: (ex: -111.8911) \n")

    if lat == "" or lon == "":
        return 40.7608, -111.8911

    return float(lat), float(lon)

def wrapper_main():
    forecast_response, gridId = forecast_wrapper(*ask_for_coords())
    periods = forecast_response["properties"]["periods"]

    '''
    Info for temperatures for each day of the week, formatted like:
        'Tuesday': {'temp': 65, 'unit': 'F', 'forecast': 'Cloudy'}
    '''
    forecast_data = fetch_data(periods)

    # Average Temperatures
    daily_avg = find_avg_temp(periods, False) # nightly = False
    nightly_avg = find_avg_temp(periods, True) # nightly = True

    return forecast_data, daily_avg, nightly_avg, gridId

def display(data):
    forecast = data[0]
    daily_avg = data[1]
    nightly_avg = data[2]
    gridId = data[3]

    unit = (list(forecast.values())[0]["unit"])

    print(f"\nForecast for {gridId} grid:\n")

    for key, value in forecast.items():
        print(f"{key}: {value["temp"]}{value["unit"]}, {value["forecast"]}")

    print(f"Daily Average: {daily_avg}{unit}")
    print(f"Nightly Average: {nightly_avg}{unit}")



# --- Main ---
def main():
    data = wrapper_main()
    display(data)

main()
