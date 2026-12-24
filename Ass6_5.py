# Q5: Can a function exist without any statements inside its body?

# Yes. Python needs at least one statement in the body.
# We use 'pass' as a placeholder.
def future_feature():
    pass

print("Function exists with an empty body")
future_feature()   # runs, but does nothing
