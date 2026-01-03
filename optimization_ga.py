import random
import numpy as np
from mamdani_controller import run_mamdani

# Fitness function
def fitness(params):
    low, medium, high = params
    errors = []

    for _ in range(10):
        temp = random.uniform(15, 35)
        hum = random.uniform(40, 90)
        stage = random.choice([2, 5, 8])

        output, _ = run_mamdani(temp, hum, stage)
        errors.append(abs(output - medium))

    return np.mean(errors)

# Genetic Algorithm parameters
POP_SIZE = 10
GENERATIONS = 15
MUTATION_RATE = 0.2

# Initial population
population = [
    [random.uniform(18, 22), random.uniform(23, 27), random.uniform(28, 32)]
    for _ in range(POP_SIZE)
]

# GA loop
for gen in range(GENERATIONS):
    population.sort(key=fitness)
    new_population = population[:2]

    while len(new_population) < POP_SIZE:
        parent1, parent2 = random.sample(population[:5], 2)
        child = [
            (parent1[i] + parent2[i]) / 2
            for i in range(3)
        ]

        if random.random() < MUTATION_RATE:
            idx = random.randint(0, 2)
            child[idx] += random.uniform(-1, 1)

        new_population.append(child)

    population = new_population

best_solution = min(population, key=fitness)

print("\nOptimized Membership Function Centers")
print("Low:", round(best_solution[0], 2))
print("Medium:", round(best_solution[1], 2))
print("High:", round(best_solution[2], 2))
