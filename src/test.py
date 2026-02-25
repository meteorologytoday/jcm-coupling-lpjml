import numpy as np
import ctypes

# Load the library
lib = ctypes.CDLL('./my_lib.so')

# Define the argument types for safety
lib.multiply_array.argtypes = [
    np.ctypeslib.ndpointer(dtype=np.float64, ndim=1, flags='C_CONTIGUOUS'),
    ctypes.c_int,
    ctypes.c_double
]

data = np.array([1.0, 2.0, 3.0], dtype=np.float64)
lib.multiply_array(data, data.size, 10.0)

print(data)  # Output: [10. 20. 30.]
