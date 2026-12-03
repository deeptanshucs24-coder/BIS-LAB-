
import random

# 1. Define the fitness function
def fitness(x):
    return x * x

# 2. Initialize parameters
POPULATION_SIZE = 10
GENERATIONS = 50
MUTATION_RATE = 0.1
CROSSOVER_RATE = 0.8
CHROMOSOME_LENGTH = 5

# 3. Create initial population
def create_population():
    return [
        random.randint(0, 31)
        for _ in range(POPULATION_SIZE)
    ]

# 4. Selection using tournament selection
def selection(population):
    a = random.choice(population)
    b = random.choice(population)
    return a if fitness(a) > fitness(b) else b

# 5. Crossover
def crossover(parent1, parent2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, CHROMOSOME_LENGTH - 1)

        mask = (1 << point) - 1

        child1 = (parent1 & mask) | (parent2 & ~mask)
        child2 = (parent2 & mask) | (parent1 & ~mask)

        return child1, child2

    return parent1, parent2

# 6. Mutation
def mutation(individual):
    if random.random() < MUTATION_RATE:
        bit = random.randint(0, CHROMOSOME_LENGTH - 1)
        individual = individual ^ (1 << bit)

    return individual

# 7. Genetic Algorithm
population = create_population()

best_solution = max(population, key=fitness)

for generation in range(GENERATIONS):

    new_population = []

    while len(new_population) < POPULATION_SIZE:

        parent1 = selection(population)
        parent2 = selection(population)

        child1, child2 = crossover(parent1, parent2)

        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.extend([child1, child2])

    population = new_population[:POPULATION_SIZE]

    current_best = max(population, key=fitness)

    if fitness(current_best) > fitness(best_solution):
        best_solution = current_best

    print("Generation:", generation + 1,
          "Best Solution:", best_solution,
          "Fitness:", fitness(best_solution))

# 8. Display final result
print("\nFinal Best Solution:", best_solution)
print("Maximum Fitness Value:", fitness(best_solution))
