from sys import getsizeof
x = 10
print(getsizeof(x))    # 28 (may vary by system)
y = 3.14
print(getsizeof(y))    # 24 (may vary)
lst = [1, 2, 3]
print(getsizeof(lst))  # 88 (may vary)