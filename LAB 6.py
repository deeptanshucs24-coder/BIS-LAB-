
import numpy as np

# 1. Define the objective function
def fitness(x):
    return x ** 2

# 2. Initialize parameters
GRID_SIZE = 5
ITERATIONS = 50
LOWER_BOUND = -10
UPPER_BOUND = 10

# 3. Initialize cellular grid
grid = np.random.uniform(
    LOWER_BOUND, UPPER_BOUND,
    (GRID_SIZE, GRID_SIZE)
)

# Evaluate fitness of all cells
fitness_grid = fitness(grid)

# Find initial best solution
best_index = np.unravel_index(
    np.argmin(fitness_grid), fitness_grid.shape
)

best_solution = grid[best_index]
best_fitness = fitness(best_solution)

# 4. Define neighborhood
def get_neighbors(grid, i, j):
    neighbors = []

    rows, cols = grid.shape

    for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        ni = (i + di) % rows
        nj = (j + dj) % cols
        neighbors.append(grid[ni, nj])

    return neighbors

# 5. Parallel Cellular Algorithm
for iteration in range(ITERATIONS):

    new_grid = grid.copy()

    # Update each cell using its neighbors
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):

            neighbors = get_neighbors(grid, i, j)

            # Find the best neighboring solution
            best_neighbor = min(
                neighbors, key=fitness
            )

            # Update cell if neighbor is better
            if fitness(best_neighbor) < fitness(grid[i, j]):

                new_value = (
                    grid[i, j] + best_neighbor
                ) / 2

                new_grid[i, j] = new_value

    # Apply all updates simultaneously
    grid = new_grid

    # Evaluate new population
    fitness_grid = fitness(grid)

    # Find best solution
    current_index = np.unravel_index(
        np.argmin(fitness_grid), fitness_grid.shape
    )

    current_best = grid[current_index]
    current_fitness = fitness(current_best)

    if current_fitness < best_fitness:
        best_solution = current_best
        best_fitness = current_fitness

    print(
        "Iteration:", iteration + 1,
        "Best Solution:", round(best_solution, 6),
        "Fitness:", round(best_fitness, 8)
    )

# 6. Display final result
print("\nOptimal Solution:", round(best_solution, 6))
print("Minimum Fitness Value:", round(best_fitness, 8))
