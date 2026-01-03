from mamdani_controller import run_mamdani
from sugeno_controller import run_sugeno

temperature = 18
humidity = 85
stage = 5   # Seedling=2, Vegetative=5, Flowering=8

mamdani_power, mamdani_mist = run_mamdani(temperature, humidity, stage)
sugeno_power, sugeno_mist = run_sugeno(temperature, humidity, stage)

print("Mamdani Controller Output")
print("Power:", mamdani_power)
print("Misting:", mamdani_mist)

print("\nSugeno Controller Output")
print("Power:", sugeno_power)
print("Misting:", sugeno_mist)
