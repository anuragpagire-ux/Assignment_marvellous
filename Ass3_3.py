def fun():
    x = 10
    # Output: 10
    print(x)

fun()
# Output: NameError: name 'x' is not defined
# x exists only inside fun(), so it is not visible outside.
print(x)
print("Error:", e)