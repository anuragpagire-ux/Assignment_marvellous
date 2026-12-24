# Q8: What happens to __name__ when:
#   (a) a Python file is executed directly
#   (b) the same file is imported as a module

print("Name in this file:", __name__)

# (a) Run this file directly  -> prints "__main__"
# (b) Import this file in another file -> __name__ becomes "Ass 7 8"
#     (the file name without .py), so the code under
#     if __name__ == "__main__": will NOT run on import.
