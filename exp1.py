
import statistics
import numpy as np

# Input array
data = [10, 20, 20, 30, 40, 50, 50, 50]

# Central Tendency Measures
mean = statistics.mean(data)
median = statistics.median(data)
mode = statistics.mode(data)
maximum = max(data)
minimum = min(data)

variance = np.var(data)
std_deviation = np.std(data)

print("Data:", data)
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)
print("Maximum:", maximum)
print("Minimum:", minimum)
print("Variance:", variance)
print("Standard Deviation:", std_deviation)
