import sys
num = int(input("Enter a value: "))   # Example input: 42

# Output: Data type: <class 'int'>
print("Data type:", type(num))

# Output: Memory address: 140234567890 (varies on each run)
print("Memory address:", id(num))

# Output: Size in bytes: 28 (on 64-bit CPython)
print("Size in bytes:", sys.getsizeof(num))