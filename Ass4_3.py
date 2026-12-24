lst = [10, 20, 30]
tpl = (10, 20, 30)

lst[0] = 100  # Output: [100, 20, 30]
print(lst)

tupl[0] = 100  # This will raise a TypeError because tuples are immutable
print(tpl)