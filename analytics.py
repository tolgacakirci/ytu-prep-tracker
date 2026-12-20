def calculate_current_status(student):
    current_points = 0.0
    completed_weight = 0.0

    for key, weight in student.WEIGHTS.items():
        score = getattr(student, key)
        if score is not None:
            current_points += score * weight
            completed_weight += weight

    remaining_weight = 1.0 - completed_weight

    return {
        "current_points": round(current_points, 2),
        "completed_weight": round(completed_weight, 2),
        "remaining_weight": round(remaining_weight, 2),
    }


def calculate_required_average(student):
    """Return needed average, 0.0 if already passed, or None if all done."""
    status = calculate_current_status(student)
    remaining_weight = status["remaining_weight"]
    needed_points = student.PASS_SCORE - status["current_points"]

    if remaining_weight == 0:
        return None

    if needed_points <= 0:
        return 0.0

    return round(needed_points / remaining_weight, 2)


def get_absence_status(student):
    remaining = student.MAX_ABSENCE - student.absence_used

    if remaining < 0:
        status = "FAILED"
    elif remaining <= 4:
        status = "CRITICAL"
    else:
        status = "SAFE"

    return {
        "used": student.absence_used,
        "max": student.MAX_ABSENCE,
        "remaining": remaining,
        "status": status,
    }


def simulate_final_score(student, hypothetical_scores):
    """Fill missing exam scores with hypothetical values and return total."""
    total = 0.0

    for key, weight in student.WEIGHTS.items():
        score = getattr(student, key)

        if score is None:
            score = hypothetical_scores.get(key)

        if score is not None:
            total += score * weight

    return round(total, 2)
