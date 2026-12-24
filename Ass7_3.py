# Q3: Use of the global keyword and when it should be used

count = 0

def increase():
    global count     # tells Python to change the global count
    count += 1

increase()
increase()
print("count =", count)   # 2

# Use 'global' only when you really need to change a global variable.
# In most cases, pass values as parameters instead.
