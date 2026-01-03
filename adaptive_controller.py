from mamdani_controller import run_mamdani
from plant_profiles import PLANT_PROFILES, STAGE_WEIGHTS

def adaptive_control(temp, hum, stage_value, plant, stage_name):

    temp_adj = temp + PLANT_PROFILES[plant]["temp_shift"]
    hum_adj = hum + PLANT_PROFILES[plant]["humidity_shift"]

    power, mist = run_mamdani(temp_adj, hum_adj, stage_value)

    weight = STAGE_WEIGHTS[stage_name]
    power = min(100, power * weight)
    mist = min(100, mist * weight)

    return power, mist
