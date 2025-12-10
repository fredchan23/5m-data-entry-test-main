import numbers


def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Strict numeric check: accept only real numeric types
    if not isinstance(x, numbers.Number) or not isinstance(y, numbers.Number):
        return -1

    # Swap using only x and y and print swapped values
    x, y = y, x
    print(x, y)


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17
if __name__ == "__main__":
    # Non-numeric first scenario: expect -1
    print(swap("Apple", 10))

    # Numeric scenario: function prints swapped values
    swap(9, 17)
