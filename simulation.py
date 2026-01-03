import matplotlib.pyplot as plt
import numpy as np
from adaptive_controller import adaptive_control

time = np.arange(0, 20)
temperature = np.linspace(22, 32, 20)
humidity = np.linspace(80, 50, 20)

power_values = []
mist_values = []

for t, h in zip(temperature, humidity):
    power, mist = adaptive_control(t, h, 5, "mint", "vegetative")
    power_values.append(power)
    mist_values.append(mist)

plt.plot(time, power_values)
plt.xlabel("Time")
plt.ylabel("Power Level (%)")
plt.title("Adaptive Power Output Over Time")
plt.show()

plt.plot(time, mist_values)
plt.xlabel("Time")
plt.ylabel("Misting Intensity (%)")
plt.title("Adaptive Misting Output Over Time")
plt.show()
