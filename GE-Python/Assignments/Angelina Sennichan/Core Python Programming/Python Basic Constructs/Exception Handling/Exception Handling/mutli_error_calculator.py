def smart_calculate(a_str, b_str):
    try:
        number_1 = int(a_str)
        number_2 = int(b_str)
        return number_1 / number_2
    except ValueError:
        print("Invalid number format")
    except ZeroDivisionError:
        print("Cannot divide by zero")

result = smart_calculate("10", "0")
