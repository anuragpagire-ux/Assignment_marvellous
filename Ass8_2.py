# Q2: Why is indentation mandatory in Python but optional in C, C++, Java?

# C, C++, Java use { } braces to mark blocks, so spaces do not matter.
# Python uses indentation instead of braces, so it is required.

x = 5
if x > 3:
    print("x is greater than 3")      # indented = inside the if
    print("Indentation defines this block")
print("Outside the block")            # not indented = outside
