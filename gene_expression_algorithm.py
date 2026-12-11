
import random

# Step 1: Define treatment options
# All values are fictional educational scores

treatment_options = {
    0: {"name": "Treatment A", "effect": 70,
        "cost": 500, "risk": 15},

    1: {"name": "Treatment B", "effect": 80,
        "cost": 700, "risk": 20},

    2: {"name": "Treatment C", "effect": 90,
        "cost": 900, "risk": 30}
}

# Step 2: Initialize parameters
population_size = 20
generations = 100
mutation_rate = 0.1
crossover_rate = 0.8

# Gene ranges
gene_ranges = [
    [0, 2],   # Treatment type
    [1, 5],   # Treatment intensity
    [1, 3],   # Schedule level
    [1, 3]    # Monitoring level
]


# Step 3: Generate random chromosome
def create_chromosome():
    return [
        random.randint(low, high)
        for low, high in gene_ranges
    ]


# Initialize population
population = [
    create_chromosome()
    for _ in range(population_size)
]


# Step 4: Gene Expression
def gene_expression(chromosome):

    treatment, intensity, schedule, monitoring = chromosome

    option = treatment_options[treatment]

    effectiveness = (
        option["effect"]
        + intensity * 2
        + schedule * 2
        + monitoring
    )

    cost = (
        option["cost"]
        + intensity * 100
        + schedule * 80
        + monitoring * 50
    )

    risk = (
        option["risk"]
        + intensity * 3
        + schedule * 2
        - monitoring * 2
    )

    return effectiveness, cost, risk


# Step 5: Fitness evaluation
def fitness(chromosome):

    effectiveness, cost, risk = gene_expression(
        chromosome
    )

    score = (
        effectiveness
        - 0.02 * cost
        - 0.5 * risk
    )

    return score


# Step 6: Selection using tournament selection
def selection(population):

    candidates = random.sample(population, 3)

    return max(candidates, key=fitness)[:]


# Step 7: Crossover
def crossover(parent1, parent2):

    if random.random() < crossover_rate:

        point = random.randint(1, 3)

        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]

        return child1, child2

    return parent1[:], parent2[:]


# Step 8: Mutation
def mutation(chromosome):

    for i in range(len(chromosome)):

        if random.random() < mutation_rate:

            low, high = gene_ranges[i]

            chromosome[i] = random.randint(
                low, high
            )

    return chromosome


# Step 9: Genetic evolution
best_solution = None

for generation in range(generations):

    # Sort population by fitness
    population.sort(key=fitness, reverse=True)

    # Preserve best chromosome
    new_population = [population[0][:]]

    while len(new_population) < population_size:

        parent1 = selection(population)
        parent2 = selection(population)

        child1, child2 = crossover(
            parent1, parent2
        )

        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.append(child1)

        if len(new_population) < population_size:
            new_population.append(child2)

    population = new_population

    current_best = max(population, key=fitness)

    if (best_solution is None or
            fitness(current_best) > fitness(best_solution)):

        best_solution = current_best[:]

    if (generation + 1) % 10 == 0:
        print(
            "Generation:", generation + 1,
            "Best Fitness:", round(fitness(best_solution), 2)
        )


# Step 10: Display best treatment plan
effectiveness, cost, risk = gene_expression(
    best_solution
)

print("\nOptimal Treatment Plan:")

print("Treatment:",
      treatment_options[best_solution[0]]["name"])

print("Treatment Intensity:", best_solution[1])
print("Schedule Level:", best_solution[2])
print("Monitoring Level:", best_solution[3])

print("\nPredicted Effectiveness:", effectiveness)
print("Estimated Cost:", cost)
print("Potential Side-effect Risk:", risk)

print("Best Fitness:", round(fitness(best_solution), 2))
