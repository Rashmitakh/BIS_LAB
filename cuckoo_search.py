
import numpy as np

# Step 1: Define objective function
def fitness(x):
    return x**2 + 4*x + 5


# Step 2: Initialize parameters
n = 15                  # Number of nests
pa = 0.25               # Discovery probability
iterations = 100

lower_bound = -10
upper_bound = 10

# Step 3: Initialize nests randomly
nests = np.random.uniform(
    lower_bound, upper_bound, n
)

# Evaluate fitness
best_index = np.argmin(fitness(nests))
best_nest = nests[best_index]
best_value = fitness(best_nest)


# Lévy flight function
def levy_flight():
    beta = 1.5

    sigma = (
        np.math.gamma(1 + beta)
        * np.sin(np.pi * beta / 2)
        / (
            np.math.gamma((1 + beta) / 2)
            * beta
            * 2**((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = np.random.normal(0, sigma)
    v = np.random.normal(0, 1)

    step = u / abs(v)**(1 / beta)

    return step


# Step 4 to 7: Cuckoo Search
for iteration in range(iterations):

    for i in range(n):

        # Generate new solution using Levy flight
        new_nest = nests[i] + 0.01 * levy_flight()

        # Keep solution within search range
        new_nest = np.clip(
            new_nest, lower_bound, upper_bound
        )

        # Select a random nest
        j = np.random.randint(n)

        # Replace if new solution is better
        if fitness(new_nest) < fitness(nests[j]):
            nests[j] = new_nest

    # Abandon worst nests
    abandon = np.random.random(n) < pa

    new_nests = np.random.uniform(
        lower_bound, upper_bound, n
    )

    nests[abandon] = new_nests[abandon]

    # Update best nest
    current_index = np.argmin(fitness(nests))
    current_best = nests[current_index]

    if fitness(current_best) < best_value:
        best_nest = current_best
        best_value = fitness(best_nest)

    print("Iteration:", iteration + 1,
          "Best X:", round(best_nest, 4),
          "Minimum Cost:", round(best_value, 4))


# Step 8: Display final result
print("\nOptimal Solution:")
print("X =", round(best_nest, 4))
print("Minimum Cost =", round(best_value, 4))
