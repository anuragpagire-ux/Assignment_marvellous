# Q7: What is a module in Python? How is it different from a function?

# Module: a file (collection of functions/variables) that we import.
# Function: a block of code inside a file that we call to do one task.

import math                 # module

def square(n):              # function
    return n * n

print(math.sqrt(16))        # function from module
print(square(4))           # our own function
