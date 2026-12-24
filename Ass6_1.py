# Q1: User-defined function and why we need functions

# Without function: same code written again and again
print("Hello Ravi")
print("Welcome to Python")
print("Hello Priya")
print("Welcome to Python")

# With function: write once, use many times
def greet(name):
    print("Hello", name)
    print("Welcome to Python")

greet("Ravi")
greet("Priya")
