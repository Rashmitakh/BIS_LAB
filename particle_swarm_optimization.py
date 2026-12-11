
import random

# Objective function
def fitness(x):
    return x**2 + 4*x + 4


# PSO parameters
particles = 10
iterations = 50

w = 0.5       # Inertia weight
c1 = 1.5      # Cognitive coefficient
c2 = 1.5      # Social coefficient

# Initialize particle positions and velocities
position = [random.uniform(-10, 10)
            for _ in range(particles)]

velocity = [random.uniform(-1, 1)
            for _ in range(particles)]

# Initialize personal best
pbest = position.copy()
pbest_value = [fitness(x) for x in position]

# Initialize global best
gbest_index = pbest_value.index(min(pbest_value))
gbest = pbest[gbest_index]

# PSO algorithm
for iteration in range(iterations):

    for i in range(particles):

        # Update velocity
        r1 = random.random()
        r2 = random.random()

        velocity[i] = (
            w * velocity[i]
            + c1 * r1 * (pbest[i] - position[i])
            + c2 * r2 * (gbest - position[i])
        )

        # Update position
        position[i] += velocity[i]

        # Evaluate fitness
        current_value = fitness(position[i])

        # Update personal best
        if current_value < pbest_value[i]:
            pbest[i] = position[i]
            pbest_value[i] = current_value

        # Update global best
        if current_value < fitness(gbest):
            gbest = position[i]

    print("Iteration:", iteration + 1,
          "Best X:", round(gbest, 4),
          "Best Value:", round(fitness(gbest), 4))


# Final result
print("\nOptimal Solution:")
print("X =", round(gbest, 4))
print("Minimum Function Value =", round(fitness(gbest), 4))
