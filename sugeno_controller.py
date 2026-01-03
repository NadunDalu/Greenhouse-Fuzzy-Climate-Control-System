def run_sugeno(temp, hum, stage):

    if temp < 18 and hum < 60:
        return 85, 70
    elif temp < 24 and hum < 70:
        return 60, 55
    elif temp < 30 and hum < 80:
        return 40, 40
    elif temp < 35:
        return 70, 30
    else:
        return 90, 60
