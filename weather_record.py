# weather_record.py

import json
import matplotlib.pyplot as plt


class WeatherRecord:
    def __init__(self, city_name, temperatures, humidity_values, conditions):
        self.city_name = city_name
        self.temperatures = temperatures
        self.humidity_values = humidity_values
        self.conditions = conditions

    def average_temperature(self):
        return sum(self.temperatures) / len(self.temperatures)

    def highest_temperature(self):
        return max(self.temperatures)

    def lowest_temperature(self):
        return min(self.temperatures)

    def average_humidity(self):
        return sum(self.humidity_values) / len(self.humidity_values)

    def count_condition(self, condition_name):
        return self.conditions.count(condition_name)

    def classify_weather(self):
        avg_temp = self.average_temperature()

        if avg_temp >= 30:
            return "Hot"
        elif avg_temp >= 20:
            return "Warm"
        elif avg_temp >= 10:
            return "Cool"
        else:
            return "Cold"

    def to_dictionary(self):
        return {
            "city_name": self.city_name,
            "temperatures": self.temperatures,
            "humidity_values": self.humidity_values,
            "conditions": self.conditions
        }

    def get_report(self):
        print("\n----------------------------")
        print(f"City: {self.city_name}")
        print(f"Average Temperature: {self.average_temperature():.2f}")
        print(f"Highest Temperature: {self.highest_temperature()}")
        print(f"Lowest Temperature: {self.lowest_temperature()}")
        print(f"Average Humidity: {self.average_humidity():.2f}")
        print(f"Weather Classification: {self.classify_weather()}")

        print(f"Sunny days: {self.count_condition('Sunny')}")
        print(f"Rainy days: {self.count_condition('Rainy')}")
        print(f"Cloudy days: {self.count_condition('Cloudy')}")
        print(f"Windy days: {self.count_condition('Windy')}")
        print("----------------------------")

    def save_report(self):
        filename = "weather.json"

        with open(filename, 'w') as outfile:
            json.dump(self.to_dictionary(), outfile, indent=4)

        print(f"{filename} saved successfully.")

    def plot_temperatures(self):
        plt.plot(self.temperatures, marker='o', linewidth=2)

        plt.title(f"Temperature Trend - {self.city_name}")
        plt.xlabel("Day")
        plt.ylabel("Temperature")
        plt.grid(True)

        plt.show()