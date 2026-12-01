import math
import matplotlib.pyplot as plt

# Input
expression = input("Enter function f(x): ")
f = lambda x: eval(expression, {"math": math, "x": x})
a = float(input("Enter lower limit (a): "))
b = float(input("Enter upper limit (b): "))
n = int(input("Enter number of intervals (n): "))

# Calculate step size
h = (b - a) / n
if n <= 0 or b <= a:
    print("Invalid input")
    exit()

# Calculate x and function values
def get_values(f, a, b, n):
    h = (b - a) / n
    x = [a + i * h for i in range(n + 1)]
    y = [f(xi) for xi in x]
    return h, x, y

# 1. Trapezoidal Rule
def trapezoidal(f, a, b, n):
    h, x, y = get_values(f, a, b, n)
    area = (h / 2) * (
        y[0] + 2 * sum(y[1:-1]) + y[-1]
    )
    return area

# 2. Simpson's 1/3 Rule
def simpson_13(f, a, b, n):
    if n % 2 != 0:
        raise ValueError("n must be even")
    h, x, y = get_values(f, a, b, n)
    area = (h / 3) * (
        y[0] + y[-1]
        + 4 * sum(y[1:-1:2])
        + 2 * sum(y[2:-1:2])
    )
    return area

# 3. Simpson's 3/8 Rule
def simpson_38(f, a, b, n):
    if n % 3 != 0:
        raise ValueError("n must be divisible by 3")
    h, x, y = get_values(f, a, b, n)
    area = 0
    for i in range(0, n, 3):
        area += (3 * h / 8) * (
            y[i] + 3*y[i+1] + 3*y[i+2] + y[i+3]
        )
    return area

# 4. Boole's Rule
def booles(f, a, b, n):
    if n % 4 != 0:
        raise ValueError("n must be divisible by 4")
    h, x, y = get_values(f, a, b, n)
    area = 0
    for i in range(0, n, 4):
        area += (2 * h / 45) * (
            7*y[i] + 32*y[i+1] + 12*y[i+2]
            + 32*y[i+3] + 7*y[i+4]
        )
    return area

# 5. Weddle's Rule
def weddle(f, a, b, n):
    if n % 6 != 0:
        raise ValueError("n must be divisible by 6")
    h, x, y = get_values(f, a, b, n)
    area = 0
    for i in range(0, n, 6):
        area += (3 * h / 10) * (
            y[i] + 5*y[i+1] + y[i+2]
            + 6*y[i+3] + y[i+4]
            + 5*y[i+5] + y[i+6]
        )
    return area
print(f"\nStep Size = {h:.4f}")
h, x, y = get_values(f, a, b, n)
print("\nFunction Values")
print("--------------------------------")
print(f"{'x':<15}{'f(x)':<15}")
print("--------------------------------")
for i in range(n + 1):
    print(f"{x[i]:<15.4f}{y[i]:<15.4f}")

# Calculate integration results
methods = [
    ("Trapezoidal", trapezoidal),
    ("Simpson's 1/3", simpson_13),
    ("Simpson's 3/8", simpson_38),
    ("Boole's", booles),
    ("Weddle's", weddle)
]
print("\nNumerical Integration Results")
print("------------------------------------------")
print(f"{'Method':<22}{'Area':<15}")
print("------------------------------------------")
for name, method in methods:
    try:
        area = method(f, a, b, n)
        print(f"{name:<22}{area:<15.6f}")
        if name == "Trapezoidal":
            print("------------------------------------------")
    except ValueError:
        print(f"{name:<22}{'Not Applicable':<15}")

# Plot area under the curve
plot_x = [
    a + i * (b - a) / 500
    for i in range(501)
]
plot_y = [f(xi) for xi in plot_x]
plt.plot(plot_x, plot_y, label="f(x)")
plt.fill_between(
    plot_x, plot_y, 0,
    alpha=0.3,
    label="Area under the curve"
)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Numerical Integration")
plt.legend()
plt.grid()
plt.show()