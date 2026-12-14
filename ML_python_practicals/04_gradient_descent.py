# Minimize y = (x + 3)^2, starting at x = 2
x = 2.0
learning_rate = 0.1
for i in range(1000):
    gradient = 2 * (x + 3)
    new_x = x - learning_rate * gradient
    if abs(new_x - x) < 1e-8:
        x = new_x
        break
    x = new_x
print('Iterations:', i + 1)
print('Minimum at x =', round(x, 6))
print('Minimum value =', round((x + 3)**2, 6))
