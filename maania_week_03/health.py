def calc_bmi(weight, height):
    """Return the BMI from weight (kg) and height (m)."""
    return weight / height ** 2


def bmi_category(bmi):
    """Return the BMI category."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    return "Obese"
