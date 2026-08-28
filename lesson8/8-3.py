def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    except TypeError:
        return "Error: Invalid input type. Please provide numbers."

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("10", 2))

