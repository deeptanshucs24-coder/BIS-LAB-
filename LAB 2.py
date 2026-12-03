
import random

# 1. Define the objective function
def fitness(x):
    return x ** 2

# 2. Initialize parameters
NUM_PARTICLES = 10
ITERATIONS = 50

W = 0.5       # Inertia weight
C1 = 1.5      # Cognitive coefficient
C2 = 1.5      # Social coefficient

# 3. Initialize particles
particles = [
    random.uniform(-10, 10)
    for _ in range(NUM_PARTICLES)
]

velocities = [
    random.uniform(-1, 1)
    for _ in range(NUM_PARTICLES)
]

# Initialize personal best positions
pbest = particles.copy()
pbest_fitness = [fitness(x) for x in particles]

# Initialize global best position
gbest_index = pbest_fitness.index(min(pbest_fitness))
gbest = pbest[gbest_index]

# 4. PSO Algorithm
for iteration in range(ITERATIONS):

    for i in range(NUM_PARTICLES):

        # Evaluate fitness
        current_fitness = fitness(particles[i])

        # Update personal best
        if current_fitness < pbest_fitness[i]:
            pbest[i] = particles[i]
            pbest_fitness[i] = current_fitness

        # Update global best
        if pbest_fitness[i] < fitness(gbest):
            gbest = pbest[i]

        # 5. Update velocity
        r1 = random.random()
        r2 = random.random()

        velocities[i] = (
            W * velocities[i]
            + C1 * r1 * (pbest[i] - particles[i])
            + C2 * r2 * (gbest - particles[i])
        )

        # Update position
        particles[i] += velocities[i]

    print(
        "Iteration:", iteration + 1,
        "Best Position:", round(gbest, 6),
        "Best Fitness:", round(fitness(gbest), 8)
    )

# 6. Display final result
print("\nOptimal Solution:", round(gbest, 6))
print("Minimum Fitness Value:", round(fitness(gbest), 8))
