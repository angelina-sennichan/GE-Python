import json

data = {
    "name": "Alex",
    "phone": "123-456-7890",
    "email": "alex@example.com"
    }

output = json.dumps(data)
print(output)

