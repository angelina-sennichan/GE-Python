def generate_fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [0, 1]
    series = generate_fibonacci(n - 1)
    series.append(series[-1] + series[-2])

    return series

print(generate_fibonacci(6))
