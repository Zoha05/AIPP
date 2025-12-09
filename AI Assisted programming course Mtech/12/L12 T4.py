# Task 4: Gradient Descent for a function that has a minimum
# f(x) = x^2 + 4x + 5

def f_prime(x):
    return 2*x + 4   # derivative

def gradient_descent(learning_rate, iterations):
    x = 0  # starting point
    for _ in range(iterations):
        x = x - learning_rate * f_prime(x)
    return x

print("\n--- Task 4: Gradient Descent Optimization (Corrected Function) ---")
lr = float(input("Enter learning rate (0.01 recommended): "))
iters = int(input("Enter number of iterations (e.g., 1000): "))

x_min = gradient_descent(lr, iters)
print("Value of x where f(x) is minimum:", x_min)
