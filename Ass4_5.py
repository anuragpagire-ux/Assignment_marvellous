s = "Python"
print(id(s)) # Output: <memory address of "Python">  (1908652375952)


s = s + "3"   # Creates a new string object because strings are immutable
print(id(s))  # Output: <a different address>  (1908652932528)
