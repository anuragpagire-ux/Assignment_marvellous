x = input("Enter number: ")
print(type(x))  #Output: <class 'str'>
# Reason: input() always returns the user's entry as text, 
# even when the user types digits. So x refers to a str object, and type(x) reports that class.