# YTU P4 Prep Tracker

<img width="1600" height="739" alt="YTU P4 Prep Tracker v1.2.1 screenshot" src="https://github.com/user-attachments/assets/e63fb58b-f6ea-4c47-9486-e7262646d05e" />

A modular Streamlit web application built in Python for
tracking exam scores, attendance limits, and pass scenarios
for the Yıldız Technical University (YTU) School of Foreign
Languages (YDYO) P4 preparatory program.

This project is the web-based evolution of my earlier CLI
tool ([`ytu-p4-grade-calculator`](https://github.com/tolgacakirci/ytu-p4-grade-calculator)),
rebuilt with an interactive interface, `Decimal`-based math
precision, unit tests, and isolated browser-session state.

## Live Demo

Use the app directly in your browser without installing
anything via Streamlit Community Cloud:

**[Launch Live App](https://ytu-prep-tracker.streamlit.app)**

> Note: No personal data is collected. All entries live
> only in your temporary browser session (`st.session_state`).
> Refreshing the page resets your inputs, and separate
> visitors never see each other's data.

## Overview

Testing different grade and attendance scenarios across
quizzes, midterms, writing/speaking assessments, and
end-of-term exams takes repetitive manual math. This tool
provides a clean web interface to track confirmed grades,
monitor the 30-hour absence limit, and simulate remaining
exams immediately.

## Features

- **Exact `Decimal` Math Engine:** Replaces binary `float`
  arithmetic with Python's `Decimal` module (`ROUND_DOWN`
  for displayed scores, `ROUND_CEILING` for required
  averages) to prevent rounding edge-case errors.
- **Live Score & Progress Tracking:** Calculates current
  points, remaining exam weight, and the exact average
  needed on remaining assessments to reach `60.00`.
- **Attendance Limit Monitor:** Tracks used absence hours
  against the 30-hour limit (input cap: 150 hrs) with
  automatic `CRITICAL` (4 hrs or fewer left) and `FAILED`
  warnings.
- **What-If Simulator:** Tests hypothetical scores for
  unentered exams without changing saved grades, and checks
  the attendance limit before reporting a pass.
- **Input Validation & Tests:** Validates score ranges
  (`0–100`), absence hours (`0–150`), and simulation keys
  via a shared `check_score` helper, backed by a `pytest`
  unit test suite.
- **Zero Personal Data & Legal Notice:** Removes all
  name/PII fields and includes a bilingual (`[TR]` / `[EN]`)
  legal disclaimer popover.
- **Session Isolation & Instant Reset:** Uses Streamlit
  `st.session_state` so multiple visitors use the public
  link simultaneously with zero data conflicts.

## Grading Weights (YTU P4)

Weighted averages are calculated using the assessment
weights below (matching `WEIGHTS` in `models.py`):

| Assessment Component | Weight | Notes |
| --- | --- | --- |
| Quiz 1 | 10% | First quiz (20% combined) |
| Quiz 2 | 10% | Second quiz (20% combined) |
| Midterm Exam | 15% | Mid-term exam |
| Writing Portfolio | 15% | Writing portfolio grade |
| Speaking Circle | 5% | Speaking circle evaluation |
| Speaking Exam | 10% | Speaking exam assessment |
| CPG | 5% | Course performance grade |
| End-of-Term Exam | 30% | Comprehensive final exam |
| **Total** | **100%** | Full weighted scale |

- **Pass Score:** 60.00
- **Max Absence:** 30 hours (input cap: 150 hrs)
- **Critical Attendance:** 4 hours or fewer remaining

> If grading weights or limits change, update `WEIGHTS`,
> `PASS_SCORE`, `MAX_ABSENCE`, `MAX_TOTAL_HOURS`, or
> `CRITICAL_ABSENCE_THRESHOLD` in `models.py` so the
> calculation logic and documentation stay in sync.

## Project Structure

- `app.py` — Streamlit web interface, tabs, legal popover,
  and session management
- `analytics.py` — `Decimal` score, required average,
  attendance, and simulation logic
- `models.py` — `P4Student` data model, shared validation,
  and official P4 rules
- `test_tracker.py` — `pytest` unit test suite (13 tests)
- `requirements.txt` — Pinned Python dependency
  (`streamlit==1.68.0`)
- `LICENSE` — MIT License
- `README.md` — Project documentation

## Getting Started (Local Optional)

### Requirements

- Python 3.12 or higher
- `streamlit==1.68.0`

### How to Run

Clone the repository and move into the project directory:

    git clone https://github.com/tolgacakirci/ytu-prep-tracker.git
    cd ytu-prep-tracker

Install dependencies:

    pip install -r requirements.txt

Run the application:

    streamlit run app.py

Run unit tests (optional):

    pip install pytest
    pytest -v

## Disclaimer

This is an unofficial student-built tool created for
personal tracking and scenario planning. It collects no
personal data and is provided "AS IS" under the MIT
License. Always verify official grades and attendance
records on YTU's official systems (OBS).

## Author

Tolga Çakırcı — [GitHub](https://github.com/tolgacakirci)
· [LinkedIn](https://www.linkedin.com/in/tolgacakirci)
