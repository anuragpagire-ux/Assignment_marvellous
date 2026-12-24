# Q5: How does Python identify the start and end of a code block?

# Python uses indentation level.
# Same indentation = same block.
# Less indentation = block has ended.

for i in range(2):
    print("Outer loop", i)          # level 1 block starts
    for j in range(2):
        print("    Inner loop", j)  # level 2 block
    print("Back to outer block")    # back to level 1
print("Program end")               # level 0, outside all blocks
