# nws-weather-cli
Terminal based weather forecast tool using the National Weather Service API. Grabs a 7-day forecast and average temperatures by location.

## How to Run

1. install requests library
```
pip install requests
```

2. Run the script

3. Enter coordinates when prompted, or press Enter to use the default (Salt Lake City, UT):
```
Insert latitude: (ex: 40.7608)
Insert longitude: (ex: -111.8911)
```

## Example Output
```
Forecast for SLC grid:

Friday: 79F, Sunny
Saturday: 76F, Sunny
Sunday: 83F, Sunny
Monday: 92F, Sunny
Tuesday: 93F, Sunny
Wednesday: 89F, Mostly Sunny
Thursday: 87F, Sunny
Daily Average: 85.6F
Nightly Average: 55.3F
```

## Notes

- Uses the [National Weather Service API](https://www.weather.gov/documentation/services-web-api)
- Coordinates must be within the United States
