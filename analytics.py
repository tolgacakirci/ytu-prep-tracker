"""Grade and attendance calculation functions for YTU P4 Prep Tracker."""

from decimal import Decimal, ROUND_CEILING, ROUND_DOWN

from models import check_score

TWO_PLACES = Decimal("0.01")


def _get_raw_status(student):
    """Calculate exact (not rounded) points and weights."""
    current_points = Decimal("0")
    completed_weight = Decimal("0")

    for key, weight in student.WEIGHTS.items():
        score = getattr(student, key)
        if score is not None:
            current_points += score * weight
            completed_weight += weight

    remaining_weight = Decimal("1") - completed_weight
    return current_points, completed_weight, remaining_weight


def calculate_current_status(student):
    """Return rounded points for display, exact points, and weights."""
    current_points, completed_weight, remaining_weight = _get_raw_status(
        student
    )

    return {
        "current_points": current_points.quantize(
            TWO_PLACES, rounding=ROUND_DOWN
        ),
        "raw_points": current_points,
        "completed_weight": completed_weight,
        "remaining_weight": remaining_weight,
    }


def calculate_required_average(student):
    """Return needed average, 0.00 if passed, or None if all done."""
    current_points, _, remaining_weight = _get_raw_status(student)
    needed_points = student.PASS_SCORE - current_points

    if remaining_weight <= Decimal("0"):
        return None

    if needed_points <= Decimal("0"):
        return Decimal("0.00")

    required = needed_points / remaining_weight
    return required.quantize(TWO_PLACES, rounding=ROUND_CEILING)


def get_absence_status(student):
    """Return attendance numbers and status: SAFE, CRITICAL, or FAILED."""
    remaining = student.MAX_ABSENCE - student.absence_used

    if remaining < 0:
        status = "FAILED"
    elif remaining <= student.CRITICAL_ABSENCE_THRESHOLD:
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
    """Fill missing exam scores with guessed values and return total."""
    if hypothetical_scores is None:
        hypothetical_scores = {}

    if not isinstance(hypothetical_scores, dict):
        raise ValueError("hypothetical_scores must be a dictionary.")

    # Validate keys and values upfront so bad input never slips through.
    validated_guesses = {}
    for key, guess in hypothetical_scores.items():
        if key not in student.WEIGHTS:
            raise ValueError(f"Unknown exam key: {key}")
        validated_guesses[key] = check_score(key, guess)

    total = Decimal("0")

    for key, weight in student.WEIGHTS.items():
        score = getattr(student, key)
        if score is None:
            score = validated_guesses.get(key)
        if score is not None:
            total += score * weight

    return total.quantize(TWO_PLACES, rounding=ROUND_DOWN)
