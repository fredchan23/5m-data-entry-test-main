def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    try:
        # Quick numeric check without introducing new variables
        x + y
    except TypeError:
        return -1

    # Swap using only x and y
    x, y = y, x

    # Print swapped values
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
