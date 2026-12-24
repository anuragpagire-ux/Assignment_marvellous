# Q2: Why avoid excessive use of global variables in large programs?

# Bad way: function changes a global variable directly
total = 0
def add_bad(m):
    global total
    total += m

add_bad(10)
add_bad(20)
print("Total (bad way):", total)

# Better way: pass data in and return the result
def add_good(current, m):
    return current + m

total = add_good(total, 10)
total = add_good(total, 20)
print("Total (good way):", total)
