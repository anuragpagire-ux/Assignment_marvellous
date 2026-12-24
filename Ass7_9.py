# Q9: Why do we write the condition if __name__ == "__main__":?

# It lets the same file work as a program AND as a module.
# Code inside this block runs only when the file is run directly.

def add(a, b):
    return a + b

if __name__ == "__main__":
    print("Running directly, test: ", add(2, 3))

# When imported, the test above is skipped, so no extra output.
