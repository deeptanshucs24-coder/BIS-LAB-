
import random

# 1. Define the objective function
def fitness(x):
    return x ** 2

# 2. Initialize parameters
POPULATION_SIZE = 20
GENE_LENGTH = 10
GENERATIONS = 100
MUTATION_RATE = 0.01
CROSSOVER_RATE = 0.8

LOWER_BOUND = -10
UPPER_BOUND = 10

# 3. Initialize population of genetic sequences
def create_population():
    return [
        [random.randint(0, 1) for _ in range(GENE_LENGTH)]
        for _ in range(POPULATION_SIZE)
    ]

# 4. Gene Expression: Convert binary genes into a real value
def gene_expression(chromosome):
    binary = int("".join(map(str, chromosome)), 2)

    max_value = (2 ** GENE_LENGTH) - 1

    x = LOWER_BOUND + (
        binary / max_value
    ) * (UPPER_BOUND - LOWER_BOUND)

    return x

# 5. Selection using tournament selection
def selection(population):
    a = random.choice(population)
    b = random.choice(population)

    if fitness(gene_expression(a)) < fitness(gene_expression(b)):
        return a.copy()
    else:
        return b.copy()

# 6. Crossover
def crossover(parent1, parent2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, GENE_LENGTH - 1)

        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]

        return child1, child2

    return parent1.copy(), parent2.copy()

# 7. Mutation
def mutation(chromosome):
    for i in range(GENE_LENGTH):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]

    return chromosome

# 8. Gene Expression Algorithm
population = create_population()

best_solution = min(
    population,
    key=lambda chromosome: fitness(gene_expression(chromosome))
)

for generation in range(GENERATIONS):

    new_population = []

    # Preserve the best chromosome (elitism)
    new_population.append(best_solution.copy())

    while len(new_population) < POPULATION_SIZE:

        parent1 = selection(population)
        parent2 = selection(population)

        child1, child2 = crossover(parent1, parent2)

        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.extend([child1, child2])

    population = new_population[:POPULATION_SIZE]

    # Evaluate expressed solutions
    current_best = min(
        population,
        key=lambda chromosome: fitness(gene_expression(chromosome))
    )

    if fitness(gene_expression(current_best)) < fitness(
        gene_expression(best_solution)
    ):
        best_solution = current_best.copy()

    x = gene_expression(best_solution)

    print(
        "Generation:", generation + 1,
        "Best Solution:", round(x, 6),
        "Fitness:", round(fitness(x), 8)
    )

# 9. Display final result
optimal_x = gene_expression(best_solution)

print("\nOptimal Solution:", round(optimal_x, 6))
print("Minimum Fitness Value:", round(fitness(optimal_x), 8))
