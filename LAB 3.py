
import random
import math

# 1. Define cities using coordinates
cities = [
    (0, 0),
    (1, 5),
    (5, 2),
    (6, 6),
    (8, 3)
]

n = len(cities)

# Calculate distance between two cities
def distance(city1, city2):
    x1, y1 = cities[city1]
    x2, y2 = cities[city2]
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# Create distance matrix
dist = [
    [distance(i, j) for j in range(n)]
    for i in range(n)
]

# 2. Initialize ACO parameters
NUM_ANTS = 10
ITERATIONS = 50
ALPHA = 1.0
BETA = 2.0
RHO = 0.5
Q = 100

# Initialize pheromone trails
pheromone = [[1.0 for j in range(n)] for i in range(n)]

# 3. Calculate route length
def route_length(route):
    total = 0
    for i in range(n):
        total += dist[route[i]][route[(i + 1) % n]]
    return total

# 4. Construct solution for each ant
def construct_route():
    start = random.randint(0, n - 1)
    route = [start]

    while len(route) < n:
        current = route[-1]
        unvisited = [
            city for city in range(n)
            if city not in route
        ]

        probabilities = []

        for city in unvisited:
            tau = pheromone[current][city] ** ALPHA
            eta = (1 / dist[current][city]) ** BETA
            probabilities.append(tau * eta)

        total = sum(probabilities)
        probabilities = [p / total for p in probabilities]

        next_city = random.choices(
            unvisited, weights=probabilities, k=1
        )[0]

        route.append(next_city)

    return route

# 5. Ant Colony Optimization
best_route = None
best_distance = float('inf')

for iteration in range(ITERATIONS):

    all_routes = []

    for ant in range(NUM_ANTS):
        route = construct_route()
        length = route_length(route)

        all_routes.append((route, length))

        if length < best_distance:
            best_distance = length
            best_route = route.copy()

    # 6. Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - RHO)

    # 7. Pheromone deposit
    for route, length in all_routes:
        deposit = Q / length

        for i in range(n):
            city1 = route[i]
            city2 = route[(i + 1) % n]

            pheromone[city1][city2] += deposit
            pheromone[city2][city1] += deposit

    print(
        "Iteration:", iteration + 1,
        "Best Distance:", round(best_distance, 3)
    )

# 8. Display final result
print("\nBest Route:")

for city in best_route:
    print(city, end=" -> ")

print(best_route[0])

print("Shortest Distance:", round(best_distance, 3))
