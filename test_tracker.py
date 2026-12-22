"""Unit tests for YTU P4 Prep Tracker models and analytics."""

from decimal import Decimal

import pytest

from analytics import (
    calculate_current_status,
    calculate_required_average,
    get_absence_status,
    simulate_final_score,
)
from models import P4Student


def test_empty_student_defaults():
    """New student starts with None scores and 0 absence."""
    student = P4Student()
    assert student.quiz_1 is None
    assert student.end_of_term is None
    assert student.absence_used == 0


def test_weights_sum_to_one():
    """Exam weights must add up to exactly 1.00 (100%)."""
    assert sum(P4Student.WEIGHTS.values()) == Decimal("1.00")


def test_invalid_scores_raise_error():
    """Out-of-range, bool, string, or non-finite scores are rejected."""
    bad_values = [-1, 100.1, True, False, "85", float("nan"), float("inf")]
    for value in bad_values:
        with pytest.raises(ValueError):
            P4Student(quiz_1=value)


def test_invalid_absence_raises_error():
    """Out-of-bounds, float, bool, or string absence values are rejected."""
    bad_values = [-1, 151, 2.5, True, "5", None]
    for value in bad_values:
        with pytest.raises(ValueError):
            P4Student(absence_used=value)


def test_calculate_current_status():
    """Weighted points and remaining weight are calculated accurately."""
    student = P4Student(quiz_1=83, quiz_2=82, midterm=73)
    status = calculate_current_status(student)
    assert status["current_points"] == Decimal("27.45")
    assert status["completed_weight"] == Decimal("0.35")
    assert status["remaining_weight"] == Decimal("0.65")


def test_rounding_down_below_pass():
    """59.99999 must round down to 59.99, never up to 60.00."""
    student = P4Student(
        quiz_1=80,
        quiz_2=80,
        midterm=80,
        writing_portfolio=80,
        speaking_circle=80,
        speaking_exam=80,
        cpg=80,
        end_of_term=Decimal("13.3333"),
    )
    status = calculate_current_status(student)
    assert status["current_points"] == Decimal("59.99")


def test_required_average_normal():
    """Required average rounds up to two decimal places."""
    student = P4Student(quiz_1=83, quiz_2=82, midterm=73)
    assert calculate_required_average(student) == Decimal("50.08")


def test_required_average_already_passed():
    """Returns 0.00 once the 60 pass score is reached with exams left."""
    student = P4Student(
        quiz_1=83,
        quiz_2=82,
        midterm=73,
        writing_portfolio=98,
        speaking_circle=90,
        cpg=90,
        speaking_exam=90,
    )
    assert calculate_required_average(student) == Decimal("0.00")


def test_required_average_all_exams_done():
    """Returns None when no exam weight remains."""
    student = P4Student(
        quiz_1=80,
        quiz_2=80,
        midterm=80,
        end_of_term=80,
        writing_portfolio=80,
        speaking_circle=80,
        speaking_exam=80,
        cpg=80,
    )
    assert calculate_required_average(student) is None


def test_absence_statuses():
    """SAFE, CRITICAL (<= 4 left), and FAILED (< 0 left) boundaries."""
    assert get_absence_status(P4Student(absence_used=25))["status"] == "SAFE"
    assert (
        get_absence_status(P4Student(absence_used=26))["status"] == "CRITICAL"
    )
    assert get_absence_status(P4Student(absence_used=30))["remaining"] == 0
    assert get_absence_status(P4Student(absence_used=31))["status"] == "FAILED"


def test_simulate_final_score():
    """Simulation adds hypothetical scores only for missing exams."""
    student = P4Student(quiz_1=80, quiz_2=80, midterm=80)
    total = simulate_final_score(
        student,
        {
            "quiz_1": 0,  # Already entered; must be ignored
            "end_of_term": 70,
            "writing_portfolio": 90,
        },
    )
    # 80*0.35 + 70*0.30 + 90*0.15 = 28 + 21 + 13.5 = 62.50
    assert total == Decimal("62.50")


def test_simulate_invalid_key_raises_error():
    """Unknown exam keys raise ValueError in simulation."""
    student = P4Student()
    with pytest.raises(ValueError):
        simulate_final_score(student, {"final_exam": 80})


def test_simulate_invalid_value_raises_error():
    """Bad values are rejected even for exams that are already entered."""
    student = P4Student(quiz_1=80)
    with pytest.raises(ValueError):
        simulate_final_score(student, {"quiz_1": "INVALID"})
