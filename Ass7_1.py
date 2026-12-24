# Q1: Difference between local and global variables

x = 10          # global variable (outside any function)

def show():
    y = 5       # local variable (inside function)
    print("Inside function: x =", x, "y =", y)

show()
print("Outside function: x =", x)
# print(y)      # Error: y is local, not visible outside
