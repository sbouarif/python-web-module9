def calculation_summary(calculations):
    counts = {"Add": 0, "Sub": 0, "Multiply": 0, "Divide": 0, "Power": 0}

    for calculation in calculations:
        counts[calculation.type] += 1

    return {"total": len(calculations), "operations": counts}
