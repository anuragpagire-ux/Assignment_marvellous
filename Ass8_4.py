# Q4: Different ways to import a module

# 1. Import whole module
import math
print(math.pi)

# 2. Import only one function
from math import sqrt
print(sqrt(81))

# 3. Import with an alias (short name)
import math as m
print(m.factorial(5))

# 4. Import everything (not recommended)
from math import *
print(floor(3.7))
