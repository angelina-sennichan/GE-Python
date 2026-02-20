import json

def validate_response(json_string):
    required_keys = ['status', 'data', 'message']

    try:
        data = json.loads(json_string)
        for key in required_keys:
            if key not in data:
                return False
        return True
    
    except json.JSONDecodeError:
        return False
    

response = '{"status": 200, "data": {"user": "Alex"}, "message": "Success"}'
print(validate_response(response))
