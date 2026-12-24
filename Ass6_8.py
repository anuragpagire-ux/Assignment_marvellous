# Q8: What happens if number of arguments does not match parameters?

def add(a, b):
    return a + b

# Correct: 2 arguments for 2 parameters
print(add(5, 3))

# Wrong: only 1 argument for 2 parameters
try:
    print(add(5))
except TypeError as e:
    print("Error:", e)
