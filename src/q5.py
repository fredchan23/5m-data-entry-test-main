def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    try:
        # Attempt modulo operation to validate numeric types
        remainder = num % divisor
    except TypeError:
        return -1
    except ZeroDivisionError:
        # Divisibility by zero is undefined; return False
        return False

    return remainder == 0


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3
if __name__ == "__main__":
    print(check_divisibility(10, 2))
    print(check_divisibility(7, 3))
