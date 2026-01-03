import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def create_fuzzy_variables():
    temperature = ctrl.Antecedent(np.arange(10, 41, 1), 'temperature')
    humidity = ctrl.Antecedent(np.arange(30, 101, 1), 'humidity')
    stage = ctrl.Antecedent(np.arange(0, 11, 1), 'stage')

    power = ctrl.Consequent(np.arange(0, 101, 1), 'power')
    misting = ctrl.Consequent(np.arange(0, 101, 1), 'misting')

    # Temperature
    temperature['very_low'] = fuzz.trapmf(temperature.universe, [10,10,14,18])
    temperature['low'] = fuzz.trimf(temperature.universe, [16,20,24])
    temperature['medium'] = fuzz.trimf(temperature.universe, [22,26,30])
    temperature['high'] = fuzz.trimf(temperature.universe, [28,32,36])
    temperature['very_high'] = fuzz.trapmf(temperature.universe, [34,38,40,40])

    # Humidity
    humidity['very_low'] = fuzz.trapmf(humidity.universe, [30,30,40,50])
    humidity['low'] = fuzz.trimf(humidity.universe, [45,55,65])
    humidity['medium'] = fuzz.trimf(humidity.universe, [60,70,80])
    humidity['high'] = fuzz.trimf(humidity.universe, [75,85,95])
    humidity['very_high'] = fuzz.trapmf(humidity.universe, [90,95,100,100])

    # Growth stage
    stage['seedling'] = fuzz.trimf(stage.universe, [0,2,4])
    stage['vegetative'] = fuzz.trimf(stage.universe, [3,5,7])
    stage['flowering'] = fuzz.trimf(stage.universe, [6,8,10])

    # Power output
    power['very_low'] = fuzz.trimf(power.universe, [0,0,20])
    power['low'] = fuzz.trimf(power.universe, [10,25,40])
    power['medium'] = fuzz.trimf(power.universe, [35,50,65])
    power['high'] = fuzz.trimf(power.universe, [60,75,90])
    power['very_high'] = fuzz.trimf(power.universe, [80,100,100])

    # Misting output
    misting['very_low'] = fuzz.trimf(misting.universe, [0,0,20])
    misting['low'] = fuzz.trimf(misting.universe, [10,25,40])
    misting['medium'] = fuzz.trimf(misting.universe, [35,50,65])
    misting['high'] = fuzz.trimf(misting.universe, [60,75,90])
    misting['very_high'] = fuzz.trimf(misting.universe, [80,100,100])

    return temperature, humidity, stage, power, misting
