# Q3: When does Python raise an IndentationError?

# It is raised when the indentation is missing or wrong.

good = "if True:\n    print('ok')"
bad = "if True:\nprint('ok')"      # print is not indented

for code in (good, bad):
    try:
        compile(code, "test", "exec")
        print("Code is correct")
    except IndentationError as e:
        print("IndentationError:", e)
