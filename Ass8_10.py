# Q10: Why are Python modules the foundation of scalable software design?

# Modules let us split a big program into small, separate files.
# Each module can be:
#   - written by a different person
#   - tested alone
#   - reused in many projects
#   - changed without breaking the rest

# Example: a "utils" module used by many programs
def clean_text(text):
    return text.strip().lower()

def add_numbers(a, b):
    return a + b

print(clean_text("  HELLO Python  "))
print(add_numbers(10, 20))
