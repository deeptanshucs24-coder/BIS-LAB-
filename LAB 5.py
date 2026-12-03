
import numpy as np

# 1. Define the objective function
def fitness(x):
    return x ** 2

# 2. Initialize parameters
N = 10
ITERATIONS = 50
LOWER_BOUND = -10
UPPER_BOUND = 10

# 3. Initialize wolf population
wolves = np.random.uniform(LOWER_BOUND, UPPER_BOUND, N)

# Initialize alpha, beta and delta wolves
alpha = beta = delta = 0
alpha_score = beta_score = delta_score = float('inf')

# 4. Grey Wolf Optimizer
for iteration in range(ITERATIONS):

    # Evaluate fitness of each wolf
    for wolf in wolves:
        score = fitness(wolf)

        if score < alpha_score:
            delta_score, delta = beta_score, beta
            beta_score, beta = alpha_score, alpha
            alpha_score, alpha = score, wolf

        elif score < beta_score:
            delta_score, delta = beta_score, beta
            beta_score, beta = score, wolf

        elif score < delta_score:
            delta_score, delta = score, wolf

    # 5. Calculate control parameter
    a = 2 - iteration * (2 / ITERATIONS)

    # Update positions of wolves
    for i in range(N):

        r1, r2 = np.random.rand(), np.random.rand()
        A1 = 2 * a * r1 - a
        C1 = 2 * r2
        D_alpha = abs(C1 * alpha - wolves[i])
        X1 = alpha - A1 * D_alpha

        r1, r2 = np.random.rand(), np.random.rand()
        A2 = 2 * a * r1 - a
        C2 = 2 * r2
        D_beta = abs(C2 * beta - wolves[i])
        X2 = beta - A2 * D_beta

        r1, r2 = np.random.rand(), np.random.rand()
        A3 = 2 * a * r1 - a
        C3 = 2 * r2
        D_delta = abs(C3 * delta - wolves[i])
        X3 = delta - A3 * D_delta

        # Average position from alpha, beta and delta
        wolves[i] = (X1 + X2 + X3) / 3

        # Keep wolves within boundaries
        wolves[i] = np.clip(
            wolves[i], LOWER_BOUND, UPPER_BOUND
        )

    print(
        "Iteration:", iteration + 1,
        "Best Solution:", round(alpha, 6),
        "Fitness:", round(alpha_score, 8)
    )

# 6. Display final result
print("\nOptimal Solution:", round(alpha, 6))
print("Minimum Fitness Value:", round(alpha_score, 8))
