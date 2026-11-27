def predict_car(row):
    # Each IF-THEN condition contributes a fixed, pre-defined score.
    score = 0

    if row["safety"] == "high":
        score += 5
    elif row["safety"] == "med":
        score += 1
    else:
        score -= 5

    if row["persons"] == "more":
        score += 3
    elif row["persons"] == "4":
        score += 1
    else:
        score -= 4

    if row["buying"] == "low":
        score += 2
    elif row["buying"] == "med":
        score += 1
    elif row["buying"] == "high":
        score -= 1
    else:
        score -= 2

    if row["maint"] == "low":
        score += 2
    elif row["maint"] == "med":
        score += 1
    elif row["maint"] == "high":
        score -= 1
    else:
        score -= 2

    if row["lug_boot"] == "big":
        score += 2
    elif row["lug_boot"] == "med":
        score += 1

    if row["doors"] in ("4", "5more"):
        score += 1

    # Final decision rules map the total score to the four classes.
    if score <= 0:
        return "unacc"
    elif score <= 5:
        return "acc"
    elif score <= 9:
        return "good"
    else:
        return "vgood"
