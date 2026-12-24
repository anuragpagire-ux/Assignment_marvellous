# Q3: Importance of indentation inside a function body

def check_number(n):
    if n > 0:
        print("Positive")      # indented inside if
    else:
        print("Not positive") # indented inside else

check_number(5)

# What happens if indentation is wrong?
bad_code = "def f():\nprint('hi')"   # body is not indented
try:
    compile(bad_code, "test", "exec")
except IndentationError as e:
    print("IndentationError:", e)
