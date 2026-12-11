ACTIVITY_MULTIPLIERS = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}


def calculate_bmr(gender, height, weight, age):
    """Calculate Basal Metabolic Rate using Mifflin-St Jeor."""

    if gender == "male":
        return 10 * weight + 6.25 * height - 5 * age + 5

    if gender == "female":
        return 10 * weight + 6.25 * height - 5 * age - 161

    raise ValueError("Invalid gender")


def calculate_tdee(bmr, activity):
    """Calculate Total Daily Energy Expenditure."""

    multiplier = ACTIVITY_MULTIPLIERS.get(activity)

    if multiplier is None:
        raise ValueError("Invalid activity level")

    return bmr * multiplier


def calculate(gender, height, weight, age, activity):
    """Calculate BMR and TDEE."""

    bmr = calculate_bmr(gender, height, weight, age)
    tdee = calculate_tdee(bmr, activity)

    return {
        "bmr": round(bmr),
        "tdee": round(tdee),
    }
