# Q4: What is the special variable __name__? Who assigns its value?

# Python automatically sets __name__ for every file.
# If the file is run directly, __name__ is "__main__".
# If the file is imported, __name__ is the module (file) name.

print("Value of __name__ :", __name__)
