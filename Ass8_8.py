# Q8: What happens internally when Python executes "import module_name"?

import sys

# Create a small module file
with open("mymod.py", "w") as f:
    f.write('print("mymod is running")\nvalue = 42\n')

import mymod          # module runs for the first time
import mymod          # already loaded, so it does NOT run again

print("Loaded in sys.modules:", "mymod" in sys.modules)
print("Value:", mymod.value)

# Internally Python:
# 1. Finds the file
# 2. Runs it once
# 3. Stores it in sys.modules (cache)
