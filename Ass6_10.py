# Q10: Can a function return multiple values? How does Python handle it?

def calc(x, y):
    return x + y, x - y     # returns two values

# Python packs them into a tuple internally: (14, 6)
print(calc(10, 4))

# We can unpack them into separate variables
s, d = calc(10, 4)
print("Sum:", s)
print("Difference:", d)
