"""
JSON Deserialization
import json
json_string = '''
{ 
    "name": "Anna",
    "age": 28,
    "is_student": true,
    "courses": ["Math", "Physics"]
}
'''

data = json.loads(json_string)
print(data["name"])
print(data["is_student"])
print(type(data))
"""

'''
JSON Serialization
import json
python_data = {
    "id": 101,
    "active": True,
    "roles": ("admin", "editor") # tuples becomes arrays
}

json_output = json.dumps(python_data, indent=4, sort_keys=True)
print(json_output)
'''

"""
import json
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

def user_serializer(obj):
    if isinstance(obj, User):
        return {"name": obj.name, "age": obj.age}
    raise TypeError("Type not serializable")
    
user = User("Bob", 20)
print(json.dumps(user, default=user_serializer))
"""
