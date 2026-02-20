def safe_divide_bonus(bonus, count):
    try:
        return bonus / count
    except ZeroDivisionError:
        return 0.0

result = safe_divide_bonus(1000, 0)
print(result)
