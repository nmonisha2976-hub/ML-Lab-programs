
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar

# Define function
def f(x):
    return (x - 3)**2

# Find minimum
result = minimize_scalar(f)

print("Minimum x:", result.x)
print("Minimum value:", result.fun)

# Generate x values
x = np.arange(0, 7, 0.5)
y = f(x)

# Display table
print("\n   x       f(x)")
print("----------------")
for i in range(len(x)):
    print("{:5.1f}   {:7.2f}".format(x[i], y[i]))

# Plot graph
x1 = np.linspace(0, 6, 100)
plt.plot(x1, f(x1), label="f(x) = (x-3)^2")
plt.scatter(result.x, result.fun, color='red',
            label="Minimum Point")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Minimum of f(x) = (x-3)^2")
plt.legend()
plt.grid()
plt.show()
