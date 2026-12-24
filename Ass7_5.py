# Q5: Meaning of __main__ in Python execution

# __main__ is the name Python gives to the file you run directly.
# It marks the starting point of the program.

print("Current name is:", __name__)

if __name__ == "__main__":
    print("This file is the main program")
