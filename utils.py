def get_category(pred):
    if pred < 15:
        return "Low "
    elif pred < 30:
        return "Moderate "
    elif pred < 50:
        return "High "
    else:
        return "Very High "


def get_tips(features):
    tips = {
        'Plane_Journey_Count': 'Reduce flights',
        'Personal_Vehicle_Km': 'Use carpooling',
        'Electricity_Kwh': 'Save electricity',
        'Diet_Type': 'Prefer plant-based diet',
    }

    return [tips[f] for f in features if f in tips]