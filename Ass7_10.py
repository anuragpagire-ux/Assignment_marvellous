# Q10: Difference between return x, return x, y, and return

def one_value(x):
    return x                # returns one value

def two_values(x, y):
    return x, y             # returns two values (as a tuple)

def no_value():
    return                  # returns None (nothing)

print("return x    ->", one_value(5))
print("return x, y ->", two_values(5, 8))
print("return      ->", no_value())
