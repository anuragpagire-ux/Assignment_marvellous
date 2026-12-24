# Q1: Steps to create and use a user-defined module

# Step 1: Create a module file (mymodule.py) with some code
module_code = '''
def greet(name):
    return "Hello " + name
'''
with open("mymodule.py", "w") as f:
    f.write(module_code)

# Step 2: Import the module
import mymodule

# Step 3: Use its functions
print(mymodule.greet("Ravi"))
