import numpy as np
import my_extension

# Create an array of floats
arr = np.array([1.0, 2.0, 3.0, 4.0], dtype=np.float64)

# The C function modifies the memory DIRECTLY
my_extension.scale_array(arr, 5.0)

print(arr)  # Output: [ 5. 10. 15. 20.]
