"""Student data model for YTU P4 Prep Tracker."""

from decimal import Decimal, InvalidOperation


def check_score(field_name, value):
    """Check that a score is empty (None) or a number from 0 to 100."""
    if value is None:
        return None

    # In Python, True and False act like numbers (1 and 0).
    # We block them here so only real numbers are accepted.
    if isinstance(value, bool) or not isinstance(
        value, (int, float, Decimal)
    ):
        raise ValueError(f"{field_name} must be a number or None.")

    try:
        dec_value = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"{field_name} is not a valid number.") from exc

    # Block special broken values like NaN or infinity.
    if not dec_value.is_finite():
        raise ValueError(f"{field_name} must be a normal number.")

    if dec_value < Decimal("0") or dec_value > Decimal("100"):
        raise ValueError(f"{field_name} must be between 0 and 100.")

    return dec_value


def _check_absence(value, max_total_hours):
    """Check that absence hours is a whole number in valid bounds."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError("absence_used must be a whole number.")

    if value < 0 or value > max_total_hours:
        raise ValueError(
            f"absence_used must be between 0 and {max_total_hours}."
        )

    return value


class P4Student:
    """Student grade and attendance model for YTU P4."""

    # Do not change this dictionary while the app is running.
    WEIGHTS = {
        "quiz_1": Decimal("0.10"),
        "quiz_2": Decimal("0.10"),
        "midterm": Decimal("0.15"),
        "end_of_term": Decimal("0.30"),
        "writing_portfolio": Decimal("0.15"),
        "speaking_circle": Decimal("0.05"),
        "speaking_exam": Decimal("0.10"),
        "cpg": Decimal("0.05"),
    }

    MAX_ABSENCE = 30
    MAX_TOTAL_HOURS = 150
    CRITICAL_ABSENCE_THRESHOLD = 4
    PASS_SCORE = Decimal("60")

    def __init__(
        self,
        quiz_1=None,
        quiz_2=None,
        midterm=None,
        end_of_term=None,
        writing_portfolio=None,
        speaking_circle=None,
        speaking_exam=None,
        cpg=None,
        absence_used=0,
    ):
        self.quiz_1 = check_score("quiz_1", quiz_1)
        self.quiz_2 = check_score("quiz_2", quiz_2)
        self.midterm = check_score("midterm", midterm)
        self.end_of_term = check_score("end_of_term", end_of_term)
        self.writing_portfolio = check_score(
            "writing_portfolio", writing_portfolio
        )
        self.speaking_circle = check_score(
            "speaking_circle", speaking_circle
        )
        self.speaking_exam = check_score("speaking_exam", speaking_exam)
        self.cpg = check_score("cpg", cpg)
        self.absence_used = _check_absence(
            absence_used, self.MAX_TOTAL_HOURS
        )

    def __str__(self):
        entered = 0
        for key in self.WEIGHTS:
            if getattr(self, key) is not None:
                entered += 1
        return (
            f"Exams entered: {entered}/{len(self.WEIGHTS)} | "
            f"Absence: {self.absence_used}/{self.MAX_ABSENCE}"
        )
