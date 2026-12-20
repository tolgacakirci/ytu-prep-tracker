import streamlit as st

from analytics import (
    calculate_current_status,
    calculate_required_average,
    get_absence_status,
    simulate_final_score,
)
from models import P4Student

EXAM_NAMES = {
    "quiz_1": "Quiz 1",
    "quiz_2": "Quiz 2",
    "midterm": "Midterm",
    "writing_portfolio": "Writing Portfolio",
    "speaking_circle": "Speaking Circle",
    "speaking_exam": "Speaking Exam",
    "cpg": "CPG",
    "end_of_term": "End-of-Term",
}

st.set_page_config(page_title="YTU P4 Grade Manager", page_icon="📊")

# Keep each visitor's data isolated in their own browser session
if "student" not in st.session_state:
    st.session_state.student = P4Student(name="Student")

student = st.session_state.student
pass_score = float(student.PASS_SCORE)
status = calculate_current_status(student)
needed_avg = calculate_required_average(student)
absence = get_absence_status(student)
current_pts = float(status["current_points"])
rem_pct = round(status["remaining_weight"] * 100)

with st.sidebar:
    st.header("P4 Grading Rules")
    for key, name in EXAM_NAMES.items():
        weight_pct = round(student.WEIGHTS[key] * 100)
        st.write(f"- {name}: **{weight_pct}%**")

    st.divider()
    st.write(f"**Pass Score:** {pass_score:.0f}")
    st.write(f"**Max Absence:** {student.MAX_ABSENCE} hrs")

    if st.button("Reset All Data", use_container_width=True):
        st.session_state.clear()
        st.rerun()

st.title("YTU P4 Grade Manager")
st.caption(f"Student: **{student.name}**")

points_col, left_weight_col, needed_col, absence_col = st.columns(4)
points_col.metric("Current Points", f"{current_pts:.2f}")
left_weight_col.metric("Remaining", f"{rem_pct}%")

needed_text = "Done" if needed_avg is None else f"{float(needed_avg):.2f}"
needed_col.metric("Required Avg.", needed_text)
absence_col.metric("Absence", f"{absence['used']} / {absence['max']}")

progress = max(0.0, min(current_pts / pass_score, 1.0))
st.progress(progress, text=f"{current_pts:.2f} / {pass_score:.2f} to pass")

if absence["status"] == "FAILED":
    st.error("Attendance: FAILED (limit exceeded).")
elif absence["status"] == "CRITICAL":
    st.warning(f"Attendance: CRITICAL ({absence['remaining']} hrs left).")

if needed_avg is not None and needed_avg > 100:
    st.error(
        f"You need {float(needed_avg):.2f} average, "
        "passing is not possible."
    )
elif needed_avg == 0.0:
    if absence["status"] == "FAILED":
        st.warning(
            f"You reached {pass_score:.0f} points, "
            "but attendance limit is exceeded."
        )
    else:
        st.success(f"You already reached the {pass_score:.0f} pass score!")
elif needed_avg is None:
    if current_pts >= pass_score and absence["status"] != "FAILED":
        st.success(f"Final result: PASS ({current_pts:.2f})")
    elif current_pts >= pass_score:
        st.error(f"Final result: FAILED by attendance ({current_pts:.2f} pts)")
    else:
        st.error(f"Final result: BELOW {pass_score:.0f}")

st.divider()

tab_grades, tab_sim = st.tabs(["Actual Grades", "What-If Simulator"])

with tab_grades:
    # Batch inputs in a form so typing does not trigger extra reruns
    with st.form("grades_form"):
        name_input = st.text_input("Student Name", value=student.name)
        grade_left, grade_right = st.columns(2)
        new_scores = {}

        for idx, (key, name) in enumerate(EXAM_NAMES.items()):
            col = grade_left if idx % 2 == 0 else grade_right
            weight_pct = round(student.WEIGHTS[key] * 100)
            saved = getattr(student, key)
            label = f"{name} ({weight_pct}%)"

            if saved is not None:
                new_scores[key] = col.number_input(
                    label,
                    min_value=0.0,
                    max_value=100.0,
                    value=float(saved),
                    step=0.5,
                )
            else:
                new_scores[key] = col.number_input(
                    label,
                    min_value=0.0,
                    max_value=100.0,
                    value=None,
                    step=0.5,
                    placeholder="Not entered",
                )

        absence_input = st.number_input(
            "Absence Hours Used",
            min_value=0,
            max_value=student.MAX_ABSENCE * 5,
            value=int(student.absence_used),
            step=1,
        )

        if st.form_submit_button("Save Changes", type="primary"):
            student.name = name_input.strip() or "Student"
            for key, val in new_scores.items():
                setattr(student, key, val)
            student.absence_used = int(absence_input or 0)
            st.rerun()

with tab_sim:
    remaining_keys = [
        key for key in EXAM_NAMES if getattr(student, key) is None
    ]

    if not remaining_keys:
        st.info("All exams are entered. Nothing left to simulate.")
    else:
        st.caption("Leave any exam empty to count it as 0 points.")
        sim_left, sim_right = st.columns(2)
        guesses = {}

        for idx, key in enumerate(remaining_keys):
            col = sim_left if idx % 2 == 0 else sim_right
            weight_pct = round(student.WEIGHTS[key] * 100)
            val = col.number_input(
                f"Expected {EXAM_NAMES[key]} ({weight_pct}%)",
                min_value=0.0,
                max_value=100.0,
                value=None,
                step=1.0,
                placeholder="Optional",
                key=f"sim_{key}",
            )
            if val is not None:
                guesses[key] = val

        total = float(simulate_final_score(student, guesses))
        diff = total - pass_score
        sign = "+" if diff >= 0 else ""

        st.divider()
        st.metric(
            "Simulated Total",
            f"{total:.2f}",
            delta=f"{sign}{diff:.2f} vs {pass_score:.0f}",
        )
        if total >= pass_score and absence["status"] != "FAILED":
            st.success("Status: PASS")
        elif total >= pass_score:
            st.warning(
                f"Score reaches {pass_score:.0f}, "
                "but attendance limit is exceeded."
            )
        else:
            points_short = pass_score - total
            st.error(
                f"Status: BELOW {pass_score:.0f} "
                f"({points_short:.2f} points short)"
            )
