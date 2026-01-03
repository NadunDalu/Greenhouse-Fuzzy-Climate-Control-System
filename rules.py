from skfuzzy import control as ctrl

def create_rules(temp, hum, stage, power, mist):

    rules = [
        ctrl.Rule(temp['very_low'] & hum['very_low'] & stage['seedling'], (power['very_high'], mist['high'])),
        ctrl.Rule(temp['very_low'] & hum['low'], (power['high'], mist['medium'])),
        ctrl.Rule(temp['very_low'] & hum['medium'], (power['high'], mist['low'])),
        ctrl.Rule(temp['low'] & hum['very_low'], (power['high'], mist['high'])),
        ctrl.Rule(temp['low'] & hum['low'], (power['medium'], mist['medium'])),

        ctrl.Rule(temp['low'] & hum['medium'], (power['medium'], mist['low'])),
        ctrl.Rule(temp['low'] & hum['high'], (power['medium'], mist['very_low'])),
        ctrl.Rule(temp['medium'] & hum['very_low'], (power['low'], mist['high'])),
        ctrl.Rule(temp['medium'] & hum['low'], (power['low'], mist['medium'])),
        ctrl.Rule(temp['medium'] & hum['medium'], (power['very_low'], mist['very_low'])),
        ctrl.Rule(temp['medium'] & hum['high'], (power['very_low'], mist['low'])),

        ctrl.Rule(temp['high'] & hum['very_low'], (power['medium'], mist['high'])),
        ctrl.Rule(temp['high'] & hum['low'], (power['medium'], mist['medium'])),
        ctrl.Rule(temp['high'] & hum['medium'], (power['low'], mist['medium'])),
        ctrl.Rule(temp['high'] & hum['high'], (power['high'], mist['low'])),
        ctrl.Rule(temp['high'] & hum['very_high'], (power['high'], mist['very_low'])),

        ctrl.Rule(temp['very_high'] & hum['low'], (power['very_high'], mist['high'])),
        ctrl.Rule(temp['very_high'] & hum['medium'], (power['very_high'], mist['medium'])),
        ctrl.Rule(temp['very_high'] & hum['high'], (power['very_high'], mist['low'])),
        ctrl.Rule(stage['seedling'] & hum['low'], (power['medium'], mist['high'])),
        ctrl.Rule(stage['vegetative'] & hum['medium'], (power['low'], mist['medium'])),

        ctrl.Rule(stage['flowering'] & hum['low'], (power['low'], mist['medium'])),
        ctrl.Rule(stage['seedling'] & temp['low'], (power['high'], mist['medium'])),
        ctrl.Rule(stage['vegetative'] & temp['medium'], (power['very_low'], mist['very_low'])),
        ctrl.Rule(stage['flowering'] & temp['high'], (power['medium'], mist['low'])),
        ctrl.Rule(temp['very_high'] & hum['very_high'], (power['high'], mist['very_low']))
    ]

    return rules
