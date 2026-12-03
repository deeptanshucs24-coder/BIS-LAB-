
import numpy as np

# 1. Define the objective function
def fitness(x):
    return x ** 2

# 2. Initialize parameters
N = 10                  # Number of nests
PA = 0.25               # Probability of discovery
ITERATIONS = 50
LOWER_BOUND = -10
UPPER_BOUND = 10
STEP_SIZE = 0.1

# 3. Initialize population of nests
nests = np.random.uniform(LOWER_BOUND, UPPER_BOUND, N)

# Evaluate initial fitness
fitness_values = np.array([fitness(x) for x in nests])

# Find the best nest
best_index = np.argmin(fitness_values)
best_nest = nests[best_index]
best_fitness = fitness_values[best_index]

# 4. Lévy flight function
def levy_flight():
    beta = 1.5
    sigma = (
        np.math.gamma(1 + beta) * np.sin(np.pi * beta / 2)
        / (
            np.math.gamma((1 + beta) / 2)
            * beta * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = np.random.normal(0, sigma)
    v = np.random.normal(0, 1)

    return u / abs(v) ** (1 / beta)

# 5. Cuckoo Search Algorithm
for iteration in range(ITERATIONS):

    for i in range(N):

        # Generate a new solution using Lévy flight
        new_nest = nests[i] + STEP_SIZE * levy_flight() * (
            nests[i] - best_nest
        )

        # Keep solution within bounds
        new_nest = np.clip(
            new_nest, LOWER_BOUND, UPPER_BOUND
        )

        # Evaluate new solution
        new_fitness = fitness(new_nest)

        # Randomly select another nest
        j = np.random.randint(N)

        # Replace if the new solution is better
        if new_fitness < fitness_values[j]:
            nests[j] = new_nest
            fitness_values[j] = new_fitness

    # 6. Abandon worst nests
    abandon = np.random.rand(N) < PA

    new_nests = np.random.uniform(
        LOWER_BOUND, UPPER_BOUND, N
    )

    nests[abandon] = new_nests[abandon]

    # Recalculate fitness
    fitness_values = np.array([fitness(x) for x in nests])

    # Update best solution
    best_index = np.argmin(fitness_values)

    if fitness_values[best_index] < best_fitness:
        best_nest = nests[best_index]
        best_fitness = fitness_values[best_index]

    print(
        "Iteration:", iteration + 1,
        "Best Solution:", round(best_nest, 6),
        "Fitness:", round(best_fitness, 8)
    )

# 7. Display final result
print("\nOptimal Solution:", round(best_nest, 6))
print("Minimum Fitness Value:", round(best_fitness, 8))
