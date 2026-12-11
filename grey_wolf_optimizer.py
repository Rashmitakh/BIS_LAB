
import numpy as np

# Step 1: Define generator limits
lower = np.array([10, 10, 10])
upper = np.array([60, 50, 40])

demand = 100

# Cost function
def fitness(P):
    p1, p2, p3 = P

    cost1 = 5*p1 + 0.02*p1**2
    cost2 = 6*p2 + 0.025*p2**2
    cost3 = 8*p3 + 0.03*p3**2

    return cost1 + cost2 + cost3


# Ensure power limits and total demand are satisfied
def repair(P):

    low = -1000
    high = 1000

    for _ in range(100):
        mid = (low + high) / 2
        adjusted = np.clip(P - mid, lower, upper)

        if np.sum(adjusted) > demand:
            low = mid
        else:
            high = mid

    return np.clip(
        P - (low + high) / 2,
        lower,
        upper
    )


# Step 2: Initialize GWO parameters
wolves = 20
iterations = 100
dimensions = 3

# Step 3: Initialize wolf positions
positions = np.random.uniform(
    lower, upper, (wolves, dimensions)
)

for i in range(wolves):
    positions[i] = repair(positions[i])


# GWO algorithm
for iteration in range(iterations):

    # Evaluate fitness
    scores = np.array([
        fitness(positions[i])
        for i in range(wolves)
    ])

    # Identify Alpha, Beta and Delta wolves
    sorted_indices = np.argsort(scores)

    alpha = positions[sorted_indices[0]].copy()
    beta = positions[sorted_indices[1]].copy()
    delta = positions[sorted_indices[2]].copy()

    # Decrease a from 2 to 0
    a = 2 - iteration * (2 / iterations)

    # Update positions of wolves
    for i in range(wolves):

        new_positions = []

        for leader in [alpha, beta, delta]:

            r1 = np.random.random(dimensions)
            r2 = np.random.random(dimensions)

            A = 2 * a * r1 - a
            C = 2 * r2

            D = abs(C * leader - positions[i])

            X = leader - A * D

            new_positions.append(X)

        # Average position from three leaders
        new_position = np.mean(
            new_positions, axis=0
        )

        # Apply constraints
        positions[i] = repair(new_position)


# Step 4: Find best solution
scores = np.array([
    fitness(positions[i])
    for i in range(wolves)
])

best_index = np.argmin(scores)
best = positions[best_index]

# Step 5: Display results
print("Optimal Power Generation:")

print("Generator 1:", round(best[0], 2), "MW")
print("Generator 2:", round(best[1], 2), "MW")
print("Generator 3:", round(best[2], 2), "MW")

print("Total Power:", round(sum(best), 2), "MW")

print("Minimum Generation Cost:",
      round(fitness(best), 2))
