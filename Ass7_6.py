# Q6: Can a function return another function? Explain conceptually.

# Yes. Functions are objects in Python, so they can be returned.

def outer():
    def inner():                 # inner function is created here
        return "Hello from inner"
    return inner                 # we return the function itself (no brackets)

f = outer()      # f now holds the inner function
print(f())      # calling it
