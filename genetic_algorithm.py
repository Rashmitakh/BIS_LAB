
import random

# Customer locations (x, y coordinates)
locations = {
    0: (0, 0),   # Delivery starting point
    1: (2, 3),
    2: (5, 4),
    3: (1, 6),
    4: (7, 2),
    5: (6, 6)
}

# Calculate distance between two locations
def distance(a, b):
    x1, y1 = locations[a]
    x2, y2 = locations[b]

    return ((x2-x1)**2 + (y2-y1)**2)**0.5


# Calculate total route distance
def route_distance(route):
    total = 0

    for i in range(len(route)-1):
        total += distance(route[i], route[i+1])

    return total + distance(route[-1], 0)


# Fitness function
def fitness(route):
    return 1 / route_distance(route)


# Generate initial population
def create_population(size):
    population = []

    for _ in range(size):
        route = [1, 2, 3, 4, 5]
        random.shuffle(route)
        population.append(route)

    return population


# Selection: Choose the best two routes
def selection(population):
    population.sort(key=fitness, reverse=True)
    return population[:2]


# Crossover: Combine two parent routes
def crossover(parent1, parent2):
    start, end = sorted(random.sample(range(5), 2))

    child = [None] * 5

    child[start:end+1] = parent1[start:end+1]

    remaining = [gene for gene in parent2
                 if gene not in child]

    j = 0
    for i in range(5):
        if child[i] is None:
            child[i] = remaining[j]
            j += 1

    return child


# Mutation: Swap two customer positions
def mutation(route):
    if random.random() < 0.2:
        i, j = random.sample(range(5), 2)
        route[i], route[j] = route[j], route[i]

    return route


# Genetic Algorithm
def genetic_algorithm():

    population = create_population(20)

    for generation in range(100):

        new_population = []

        # Preserve best routes
        best = selection(population)
        new_population.extend([best[0][:], best[1][:]])

        while len(new_population) < 20:

            parent1, parent2 = random.choices(
                population, k=2
            )

            child = crossover(parent1, parent2)
            child = mutation(child)

            new_population.append(child)

        population = new_population

    best_route = max(population, key=fitness)

    print("Best Delivery Route:")
    print([0] + best_route + [0])

    print("Minimum Distance:",
          round(route_distance(best_route), 2))


# Run the algorithm
genetic_algorithm()
