# Q6: Why is "from module import *" discouraged in professional code?

# It imports ALL names, so we cannot tell where a name came from,
# and it can overwrite names we already have.

from math import *

def sqrt(x):            # this silently replaces math.sqrt
    return "my own sqrt"

print(sqrt(16))         # prints our function, not math's
