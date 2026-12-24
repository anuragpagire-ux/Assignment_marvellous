# Q9: What is a return value in a function?

# return sends a value back from the function to the caller
def square(n):
    return n * n

result = square(4)   # result gets the returned value 16
print("Square of 4 is", result)

# Function without return gives None
def say_hello():
    print("Hello")

x = say_hello()
print("Value returned:", x)   # None
