# Q9: What happens if a module contains print statements outside any function?

# Code outside functions runs as soon as the module is imported.

with open("printmod.py", "w") as f:
    f.write('print("Printing when imported!")\n'
            'def show():\n'
            '    print("inside show()")\n')

import printmod        # the print runs right here
printmod.show()        # only this prints from the function
