import json
from datetime import datetime

class Employee:
    def __init__(self, name, hire_date):
        self.name = name
        self.hire_date = hire_date

class CustomEncoder(json.JSONEncoder):
    def default(self, obj):
        # datetime objects converted to string because json does not support datetime
        if isinstance(obj, datetime):
            return obj.strftime("%Y-%m-%d")
        
        # Emplyee objects converted to a dictionary
        if isinstance(obj, Employee):
            return{
                "name": obj.name,
                "hire_date": obj.hire_date
                }
        
        return super().default(obj)# base class handle anything else
    
e = Employee("Alex", datetime(2024, 1, 15))
print(json.dumps(e, cls=CustomEncoder))
