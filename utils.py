def calculate_risk(row):
    score = 0
    reasons = []

    if row["avg_usage"] < 50:
        score += 2
        reasons.append("Low usage")

    if row["ticket_count"] > 5:
        score += 1
        reasons.append("High support tickets")

    if row["nps_score"] < 6:
        score += 2
        reasons.append("Low NPS")

    if score >= 3:
        return "High", ", ".join(reasons)
    elif score == 2:
        return "Medium", ", ".join(reasons)
    else:
        return "Low", "Healthy customer"