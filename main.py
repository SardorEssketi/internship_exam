from weather_record import WeatherRecord
import json

records = [
    WeatherRecord(
        "Tashkent",
        [20, 34, 35, 36, 32, 39, 40],
        [70, 30, 10, 5, 4, 6, 2],
        ["Rainy", "Cloudy", "Sunny", "Sunny", "Windy", "Sunny"]
    ),

    WeatherRecord(
        "Kokand",
        [40, 36, 38, 39, 31, 33, 41],
        [2, 1, 2, 3, 2, 7, 2],
        ["Sunny", "Sunny", "Sunny", "Sunny", "Cloudy", "Sunny"]
    ),

    WeatherRecord(
        "Astana",
        [18, 16, 13, 22, 20, 17, 19],
        [70, 87, 90, 40, 30, 40, 45],
        ["Rainy", "Rainy", "Rainy", "Cloudy", "Windy", "Windy"]
    ),

    WeatherRecord(
        "Murmansk",
        [6, 12, 15, 16, 2, 9],
        [20, 10, 20, 13, 17, 19, 24],
        ["Cloudy", "Cloudy", "Cloudy", "Sunny", "Windy", "Sunny"]
    ),

    WeatherRecord(
        "Ferghana",
        [36, 33, 35, 36, 32, 39],
        [3, 2, 3, 5, 4, 6, 2],
        ["Sunny", "Sunny", "Sunny", "Sunny", "Windy", "Sunny"]
    )
]

# for record in records:
#     record.get_report()


# all_reports = []
# for record in records:
#     all_reports.append(record.to_dictionary())
#
# with open("weather.json", "w") as outfile:
#     json.dump(all_reports, outfile, indent=4)
# print("weather.json saved successfully.")

# with open("weather.json", "r") as file:
#     data = json.load(file)
#     print(data)

records[0].plot_temperatures()