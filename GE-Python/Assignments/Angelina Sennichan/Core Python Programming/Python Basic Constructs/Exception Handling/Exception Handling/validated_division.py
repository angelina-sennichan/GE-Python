def divide_sales(num, den):
    try:
        result = num / den
    except ZeroDivisionError:
        return 0
    else:
        print(f"Success: {result}")
    finally:
        print("Log closed")

divide_sales(100, 20)
