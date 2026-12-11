
import numpy as np

# Step 1: Define traffic density at 9 intersections
traffic = np.array([
    [80, 120, 60],
    [100, 150, 90],
    [70, 110, 130]
])

rows, cols = traffic.shape

# Step 2: Initialize parameters
min_green = 20
max_green = 60
neighbor_weight = 0.3
penalty = 0.0005
iterations = 100

# Initial green signal timings
grid = np.full((rows, cols), 30, dtype=int)


# Step 3: Calculate total traffic cost
def calculate_cost(grid):

    total_cost = 0

    for i in range(rows):
        for j in range(cols):

            neighbor_wait = []

            # Check four neighboring intersections
            for di, dj in [
                (-1, 0), (1, 0),
                (0, -1), (0, 1)
            ]:

                ni, nj = i + di, j + dj

                if 0 <= ni < rows and 0 <= nj < cols:

                    wait = traffic[ni][nj] * (
                        1 - grid[ni][nj] / max_green
                    )

                    neighbor_wait.append(wait)

            avg_wait = (
                np.mean(neighbor_wait)
                if neighbor_wait else 0
            )

            effective_demand = (
                traffic[i][j] + neighbor_weight * avg_wait
            )

            g = grid[i][j]

            total_cost += (
                effective_demand / (g + 1)
                + penalty * g**2
            )

    return total_cost


# Step 4: Parallel Cellular Algorithm
for iteration in range(iterations):

    # Take a snapshot of the previous grid
    old_grid = grid.copy()

    # Store updated signal timings
    new_grid = old_grid.copy()

    for i in range(rows):
        for j in range(cols):

            neighbor_wait = []

            # Find neighboring intersections
            for di, dj in [
                (-1, 0), (1, 0),
                (0, -1), (0, 1)
            ]:

                ni, nj = i + di, j + dj

                if 0 <= ni < rows and 0 <= nj < cols:

                    wait = traffic[ni][nj] * (
                        1 - old_grid[ni][nj] / max_green
                    )

                    neighbor_wait.append(wait)

            avg_wait = (
                np.mean(neighbor_wait)
                if neighbor_wait else 0
            )

            effective_demand = (
                traffic[i][j] + neighbor_weight * avg_wait
            )

            # Find the best green signal time
            best_green = min(
                range(min_green, max_green + 1),
                key=lambda g:
                    effective_demand / (g + 1)
                    + penalty * g**2
            )

            new_grid[i][j] = best_green

    # Update all cells simultaneously
    grid = new_grid

    # Stop if no cell changes
    if np.array_equal(old_grid, new_grid):
        break


# Step 5: Display final results
print("Initial Green Signal Timings:")
print(np.full((rows, cols), 30))

print("\nOptimized Green Signal Timings:")
print(grid)

print("\nFinal Traffic Management Cost:")
print(round(calculate_cost(grid), 4))

print("\nTotal Iterations:", iteration + 1)
