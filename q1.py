def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Check if both x and y are numeric (int or float)
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        return -1
    
    # Swap x and y using arithmetic operations (only x and y as variables)
    x = x + y
    y = x - y
    x = x - y
    
    # Print the swapped values
    print(f"Swapped values: x = {x}, y = {y}")


# Task 2
# Invoke the function "swap" using the following scenarios:
print("Test case 1: swap('Apple', 10)")
swap("Apple", 10)

print("\nTest case 2: swap(9, 17)")
swap(9, 17)
