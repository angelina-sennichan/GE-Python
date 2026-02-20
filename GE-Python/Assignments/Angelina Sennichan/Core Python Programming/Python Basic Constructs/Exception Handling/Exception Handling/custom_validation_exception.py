class InvalidAgeError(Exception):
    pass

def validate_age(age):
    if age < 18 or age > 100:
        raise InvalidAgeError(f"Age {age} is invalid")
    return "Valid"

try:
    validate_age(15)
except InvalidAgeError:
    print("InvalidAgeError")
