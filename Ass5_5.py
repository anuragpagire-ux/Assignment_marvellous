ba = bytearray([65, 66, 67])
ba[0] = 97   # 97 is the ASCII code for 'a'
# Output: bytearray(b'aBC')
# Allowed because bytearray is mutable, unlike bytes.
print(ba)