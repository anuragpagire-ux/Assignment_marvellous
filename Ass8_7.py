# Q7: How does modular programming improve reusability, testing and maintenance?

# Put related functions in one module, then reuse them anywhere.

def area_of_square(side):
    return side * side

def area_of_rectangle(l, w):
    return l * w

# Reuse in different programs (just import the module)
print("Square area:", area_of_square(4))
print("Rectangle area:", area_of_rectangle(3, 5))

# Testing: each function can be checked alone
print("Test square:", area_of_square(2) == 4)
# Maintenance: fix a function in one place, all programs get the fix
