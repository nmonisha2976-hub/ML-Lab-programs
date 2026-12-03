
import statistics
import math
import numpy as np
import scipy

# Define two arrays
a = np.array([10, 20, 30, 40])
b = np.array([2, 4, 5, 8])

# Arithmetic Operations
print("Array A:", a)
print("Array B:", b)

print("\nAddition:", np.add(a, b))
print("Subtraction:", np.subtract(a, b))
print("Multiplication:", np.multiply(a, b))
print("Division:", np.divide(a, b))
print("Exponentiation:", np.power(a, b))
print("Modulus:", np.mod(a, b))

# Using Statistics Library
print("\nMean of A:", statistics.mean(a))
print("Median of A:", statistics.median(a))

# Using Math Library
print("\nSquare Root of 25:", math.sqrt(25))
print("Power of 2^3:", math.pow(2, 3))

# Using SciPy
from scipy import stats
print("\nGeometric Mean of A:", stats.gmean(a))
