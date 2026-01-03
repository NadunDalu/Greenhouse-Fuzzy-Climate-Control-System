import random
import time
import numpy as np

from mamdani_controller import run_mamdani
from sugeno_controller import run_sugeno

# Number of simulations
NUM_TESTS = 20

# Storage lists
mamdani_times = []
sugeno_times = []

mamdani_outputs = []
sugeno_outputs = []

mamdani_power = []
sugeno_power = []

# Run random simulations
for _ in range(NUM_TESTS):

    # Random weather conditions
    temperature = random.uniform(15, 35)
    humidity = random.uniform(40, 90)
    stage = random.choice([2, 5, 8])  # Seedling, Vegetative, Flowering

    # Mamdani Controller
    start_time = time.time()
    mp, _ = run_mamdani(temperature, humidity, stage)
    mamdani_times.append(time.time() - start_time)
    mamdani_outputs.append(mp)
    mamdani_power.append(mp)

    # Sugeno Controller
    start_time = time.time()
    sp, _ = run_sugeno(temperature, humidity, stage)
    sugeno_times.append(time.time() - start_time)
    sugeno_outputs.append(sp)
    sugeno_power.append(sp)

# Performance metrics calculation
results = {
    "Mamdani": {
        "Avg Response Time": round(np.mean(mamdani_times), 6),
        "Avg Error": round(np.std(mamdani_outputs), 4),
        "Energy Usage": round(np.mean(mamdani_power), 2),
        "Smoothness Score": round(1 / (np.std(mamdani_outputs) + 1), 4)
    },
    "Sugeno": {
        "Avg Response Time": round(np.mean(sugeno_times), 6),
        "Avg Error": round(np.std(sugeno_outputs), 4),
        "Energy Usage": round(np.mean(sugeno_power), 2),
        "Smoothness Score": round(1 / (np.std(sugeno_outputs) + 1), 4)
    }
}

# Print results in clean structured format
print("\nPerformance Evaluation Results\n")

for controller, metrics in results.items():
    print(f"{controller}:")
    for key, value in metrics.items():
        print(f"  {key}: {value}")
    print()