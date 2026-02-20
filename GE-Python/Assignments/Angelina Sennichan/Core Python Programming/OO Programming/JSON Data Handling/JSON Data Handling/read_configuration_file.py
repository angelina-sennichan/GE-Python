import json

try:
    with open("config.json", "r") as file:
        config = json.load(file)
        print(config["app_name"])
except FileNotFoundError:
    print("Configuration file is not found.")

    
