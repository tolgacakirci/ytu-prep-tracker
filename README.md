# YTU P4 Prep Tracker

<img width="1600" height="751" alt="latest" src="https://github.com/user-attachments/assets/1ce33fbb-a03b-47d3-9344-34729462da97" />

**Current Version:** `v1.2.2`

A modular Streamlit web app built in Python for
tracking exam scores, attendance limits, and pass
scenarios for the Yıldız Technical University (YTU)
School of Foreign Languages (YDYO) P4 preparatory
program.

Built primarily for P4, it can also be used by other
prep levels (P1–P4) when exam weights match (leave
absence at `0` for P1–P3).

This project is the web-based evolution of my earlier
CLI tool
([`ytu-p4-grade-calculator`](https://github.com/tolgacakirci/ytu-p4-grade-calculator)),
rebuilt with an interactive UI, `Decimal`-based math
precision, unit tests, and isolated session state.

## Live Demo

Use the app directly in your browser with no setup
required via Streamlit Community Cloud:

**[Launch Live App](https://ytu-prep-tracker.streamlit.app)**

> Note: No personal data is requested or stored
> permanently (no database). All entries stay only
> in your isolated temporary session state
> (`st.session_state`) and clear when your session
> ends, the page refreshes, or data is reset.
> Separate visitors never see each other's data.

## Overview

Testing grade and attendance scenarios across
quizzes, midterms, writing/speaking assessments, and
end-of-term exams takes repetitive manual math. This
tool gives students a clean interface to track
confirmed grades, monitor the P4 30-hour absence
limit, and simulate remaining exams immediately.

## Features

- **Exact `Decimal` Math Engine:** Uses Python's
  `Decimal` module (`ROUND_DOWN` for displayed
  scores, `ROUND_CEILING` for required averages)
  instead of binary `float` arithmetic to avoid
  rounding edge-case drift.
- **Live Score & Progress Tracking:** Calculates
  current points, remaining exam weight, and the
  exact average needed on remaining exams to reach
  `60.00`.
- **Bilingual Usage Popovers (`[TR]` / `[EN]`):**
  Side-by-side `[TR] Bilgi & Uyarılar` and
  `[EN] Info & Warnings` popovers above the metrics
  cover P1–P4 compatibility, the `0–100` scale,
  mobile **"Save Changes"** usage, `What-If` steps,
  accuracy, and privacy.
- **P4-Specific Attendance Monitor:** Tracks absence
  hours against the 30-hour limit (input cap:
  150 hrs) with `CRITICAL` (4 hrs or fewer left)
  and `FAILED` warnings. Both
  `Absence Hours Used` and sidebar
  `Max Absence: 30 hrs` carry
  `(Only for P4 Students)` labels.
- **What-If Simulator:** Tests hypothetical scores
  for unentered exams without altering saved grades,
  counts empty fields as `0`, and checks attendance
  before reporting a pass.
- **Input Validation & Tests:** Validates scores
  (`0–100`), absence hours (`0–150`), and simulation
  keys via a shared `check_score` helper, backed by
  a `pytest` unit test suite.
- **Zero Personal Data & Split Legal Notices:**
  Includes no name or PII fields. Footer provides
  separate `[TR] Yasal Uyarı` and
  `[EN] Legal Notice` popovers, cleanly stacked on
  mobile with no label truncation.
- **Session Isolation & Instant Reset:** Isolates
  visitors via `st.session_state` with a one-click
  `Reset All Data` button in the sidebar.

## Grading Weights (YTU P4)

Weighted averages use the assessment weights below
(matching `WEIGHTS` in `models.py`). Other prep
levels (P1–P4) may use the grade tracker if their
weights match.

| Assessment | Weight | Notes |
| --- | --- | --- |
| Quiz 1 | 10% | First quiz (20% combined) |
| Quiz 2 | 10% | Second quiz (20% combined) |
| Midterm Exam | 15% | Mid-term exam |
| Writing Portfolio | 15% | Portfolio (0–100) |
| Speaking Circle | 5% | Speaking circle score |
| Speaking Exam | 10% | Speaking exam score |
| CPG | 5% | Course performance grade |
| End-of-Term Exam | 30% | Comprehensive final |
| **Total** | **100%** | Full weighted scale |

- **Pass Score:** 60.00
- **Max Absence:** 30 hrs (Only for P4 Students;
  input cap: 150 hrs)
- **Critical Attendance:** 4 hrs or fewer remaining
- **Score Input Scale:** 0–100 (e.g., enter `80`
  for 40/50 on Midterm, `99` for 198/200 on Writing)

> If grading rules change, update `WEIGHTS`,
> `PASS_SCORE`, `MAX_ABSENCE`, `MAX_TOTAL_HOURS`, or
> `CRITICAL_ABSENCE_THRESHOLD` in `models.py` so the
> calculation logic and docs stay in sync.

## Changelog Highlights

- **v1.2.2:** Added bilingual `[TR]` / `[EN]` usage
  info popovers above metrics, split footer legal
  notices into `[TR] Yasal Uyarı` and
  `[EN] Legal Notice`, added
  `(Only for P4 Students)` labels to absence
  fields, and refined temporary session state
  privacy wording.
- **v1.2.1 / v1.2.0:** Migrated math to `Decimal`,
  removed PII fields, added `pytest` suite, and
  fixed `Reset All Data` widget clearing.

## Project Structure

- `app.py` — Streamlit UI, bilingual info and legal
  popovers, tabs, and session management
- `analytics.py` — `Decimal` score, required avg.,
  attendance, and simulation logic
- `models.py` — `P4Student` model, shared input
  validation, and official P4 rules
- `test_tracker.py` — `pytest` unit test suite
  (13 tests)
- `requirements.txt` — Pinned dependency
  (`streamlit==1.68.0`)
- `LICENSE` — MIT License
- `README.md` — Project documentation

## Getting Started (Local Optional)

### Requirements

- Python 3.12 or higher
- `streamlit==1.68.0`

### How to Run

Clone the repository and enter the directory:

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

This is an unofficial student-built tool for
personal tracking and scenario planning. It collects
no personal data and is provided "AS IS" under the
MIT License. Hosting access logs follow Streamlit
Community Cloud's own policies. Always verify
official grades and attendance on YTU OBS.

## Author

Tolga Çakırcı —
[GitHub](https://github.com/tolgacakirci) ·
[LinkedIn](https://www.linkedin.com/in/tolgacakirci)
