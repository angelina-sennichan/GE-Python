def get_age(input_str):
    try:
        return int(input_str)
    except ValueError:
        return -1

age = get_age("twenty")
print(age)
