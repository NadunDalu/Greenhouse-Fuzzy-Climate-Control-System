from skfuzzy import control as ctrl
from membership_functions import create_fuzzy_variables
from rules import create_rules

def run_mamdani(temp_val, hum_val, stage_val):

    temperature, humidity, stage, power, mist = create_fuzzy_variables()
    rules = create_rules(temperature, humidity, stage, power, mist)

    system = ctrl.ControlSystem(rules)
    simulation = ctrl.ControlSystemSimulation(system)

    simulation.input['temperature'] = temp_val
    simulation.input['humidity'] = hum_val
    simulation.input['stage'] = stage_val

    simulation.compute()

    # Handle cases where no rules fire
    power = simulation.output.get('power', 0.0)
    misting = simulation.output.get('misting', 0.0)

    return power, misting