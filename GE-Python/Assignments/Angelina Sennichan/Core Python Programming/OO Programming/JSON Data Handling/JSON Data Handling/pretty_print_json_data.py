import json

def pretty_print(data):
    formatted_data = json.dumps(data, indent=2)
    print(formatted_data)

data = {"user": {"name": "Alex", "age": 25, "city": "Mumbai"}}
pretty_print(data)
