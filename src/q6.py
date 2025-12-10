def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    # Use a while loop to iterate through the list and find the first negative
    i = 0
    length = len(lst)
    while i < length:
        try:
            if lst[i] < 0:
                return lst[i]
        except TypeError:
            # If element not comparable to 0, skip it
            pass
        i += 1

    return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]
if __name__ == "__main__":
    print(find_first_negative([3, 5, -1, 7, -2, 8]))
    print(find_first_negative([2, 10, 7, 0]))
