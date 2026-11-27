def predict_car(row):
    safety = str(row["safety"]).lower()
    persons = str(row["persons"]).lower()
    buying = str(row["buying"]).lower()
    maint = str(row["maint"]).lower()
    boot = str(row["lug_boot"]).lower()

    # Rule 1: Low safety or capacity for only two people is unacceptable.
    if safety == "low" or persons == "2":
        return "unacc"

    # Rule 2: Very high purchase and maintenance costs are unacceptable
    # when safety is not high.
    if buying == "vhigh" and maint in ("vhigh", "high") and safety != "high":
        return "unacc"

    # Rule 3: Very favourable combinations receive the highest category.
    if (safety == "high" and persons == "more" and boot == "big"
            and buying in ("low", "med") and maint in ("low", "med")):
        return "vgood"

    # Rule 4: High safety, good passenger capacity and reasonable cost
    # indicate a good vehicle.
    if (safety == "high" and persons in ("4", "more")
            and buying in ("low", "med") and maint in ("low", "med")
            and boot in ("med", "big")):
        return "good"

    # Rule 5: Remaining cars with at least medium safety and more than
    # two seats are acceptable if neither cost is very high.
    if (safety in ("med", "high") and persons in ("4", "more")
            and buying != "vhigh" and maint != "vhigh"):
        return "acc"

    # Default rule: conservative classification.
    return "unacc"
