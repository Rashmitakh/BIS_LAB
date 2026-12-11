
import numpy as np
import random

# Step 1: Define 8 cities with coordinates
cities = np.array([
    [0, 0],    # City 0
    [2, 4],    # City 1
    [5, 2],    # City 2
    [6, 6],    # City 3
    [8, 3],    # City 4
    [3, 7],    # City 5
    [1, 5],    # City 6
    [7, 8]     # City 7
])

n = len(cities)

# Step 2: Initialize ACO parameters
num_ants = 8
iterations = 100

alpha = 1.0       # Pheromone importance
beta = 2.0        # Distance importance
rho = 0.5         # Evaporation rate
Q = 100           # Pheromone deposit constant

# Calculate distance matrix
distance = np.zeros((n, n))

for i in range(n):
    for j in range(n):
        distance[i][j] = np.linalg.norm(
            cities[i] - cities[j]
        )

# Initialize pheromone trails
pheromone = np.ones((n, n))


# Step 3: Calculate probability of choosing next city
def choose_next_city(current, unvisited):

    probabilities = []

    for city in unvisited:
        tau = pheromone[current][city] ** alpha
        eta = (1 / distance[current][city]) ** beta

        probabilities.append(tau * eta)

    total = sum(probabilities)

    probabilities = [p / total for p in probabilities]

    return random.choices(
        unvisited, weights=probabilities, k=1
    )[0]


# Construct a route for each ant
def construct_route():

    route = [0]
    unvisited = list(range(1, n))

    while unvisited:
        current = route[-1]

        next_city = choose_next_city(
            current, unvisited
        )

        route.append(next_city)
        unvisited.remove(next_city)

    # Return to starting city
    route.append(0)

    return route


# Calculate total route distance
def route_distance(route):

    total = 0

    for i in range(len(route) - 1):
        total += distance[route[i]][route[i+1]]

    return total


# Step 4 and 5: ACO algorithm
best_route = None
best_distance = float('inf')

for iteration in range(iterations):

    all_routes = []

    # Each ant constructs a route
    for ant in range(num_ants):

        route = construct_route()
        dist = route_distance(route)

        all_routes.append((route, dist))

        if dist < best_distance:
            best_distance = dist
            best_route = route

    # Evaporate pheromones
    pheromone *= (1 - rho)

    # Deposit pheromones
    for route, dist in all_routes:

        deposit = Q / dist

        for i in range(len(route) - 1):
            a = route[i]
            b = route[i+1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

# Step 6: Display best solution
print("Best Delivery Route:")

print(" -> ".join(map(str, best_route)))

print("Shortest Distance:",
      round(best_distance, 2))
