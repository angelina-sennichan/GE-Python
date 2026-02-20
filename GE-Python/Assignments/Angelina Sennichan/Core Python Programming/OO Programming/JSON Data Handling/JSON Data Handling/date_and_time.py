import json
from datetime import datetime

def serialize_datetime(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()

data = {"Date_and_time": datetime.now()}
print(json.dumps(data, default= serialize_datetime))
# print(output)