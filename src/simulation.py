import json


def load_simulation_data():

    with open("data/sample_weather.json", "r") as file:

        data = json.load(file)

    return data["cities"]