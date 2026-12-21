# Brick 7 — Test Plan v1, First Code, Unit Tests, Coverage, Black-Box Tables and V(G) · BackOnTrack

**Author:** Krists Putans (working alone) · **Product:** BackOnTrack (Bricks 1, 3, 5) · **File:** `docs/07-testing.md` · **Version:** 21 December 2026

**Run every test with one command** (from the repository root):

```
python -m pytest --cov=backontrack --cov-branch --cov-report=term-missing
```

Code: `backontrack/rules.py` · Tests: `tests/test_rules.py` (UT-nn), `tests/test_blackbox.py` (BB-nn) · Install once: `python -m pip install -r requirements-dev.txt`

---

## 0. Tools and techniques

| Tool / technique | Why |
|---|---|
| Python 3.12+ | Already installed on my machine; the rules are small and need no framework. |
| pytest | One command runs every test; `parametrize` turns each black-box table row into a test. Free, MIT licence, maintained since 2004. |
| pytest-cov (coverage.py) | Statement and branch coverage from the same command. Free, MIT licence; runs locally, keeps no data elsewhere. |
| TDD (red → green → refactor) | Tests for `deadline_status` were committed before the code (see commit history). |
| Equivalence partitioning + boundary values | Black-box tables of section 4. |
| Mermaid flowchart | Flow graph of section 5, drawn by GitHub from text. |
| GitHub Issues | Defect record with `bug`, severity and priority labels. |

**AI use:** Claude (Anthropic) was used to draft the code, the tests and this file. I ran every test and the coverage command myself, and the numbers in sections 3 and 8 are the tool's output.

---

## 1. Test Plan v1

| Part | Plan |
|---|---|
| **Scope — in** | The rules module `backontrack/rules.py`: deadline status (FR-10), this week's list (FR-01), category filter (FR-06), description length (FR-03), mistake-report check (FR-08). |
| **Scope — out** | Page layout and styling; hosting itself; increment 2 (office details, "submitted" ticks); the weekly-message generator (cut in Brick 3). |
| **Five types of testing — who and when** | **Unit:** me, on every commit, with pytest (this brick). · **Integration:** me, 1 Dec 2026 — the page loads the data file and calls the rules; FR-09, FR-11. · **System:** me, 8 Dec 2026 — the deployed GitHub Pages site against every FR verification line of Brick 5. · **User acceptance:** three first-time evening-class learners, 15 Dec 2026 — NFR-03 (first deadline found in under 30 s). · **Performance:** me, 15 Dec 2026 — NFR-01, 10 loads on a 4G phone with 60 deadlines, all under 3 s. |
| **Tools** | Python, pytest, pytest-cov, a phone and a stopwatch (performance, acceptance), GitHub Issues. |
| **Entry criteria** | The code is on `main`; the one command runs; the data file has every required field. |
| **Exit criteria** | All tests pass; statement coverage ≥ 85 % and branch coverage ≥ 80 %; no open defect of high severity; NFR-01 and NFR-03 met. |
| **Defect process** | Every failure becomes a GitHub Issue: one-line title, steps, expected, actual; labels `bug`, `severity: high/medium/low`, `priority: high/medium/low`. A fixed defect gets the test that exposed it, so it cannot return unseen. |

---

## 2. Unit tests

All in `tests/test_rules.py`. Each prepares its own fictional data and receives "today" as a parameter, so none depends on the real date.

| ID | Test (named after its behaviour) | FR | Result |
|---|---|---|---|
| UT-01 | `test_status_is_passed_one_day_after_due` | FR-10 | pass |
| UT-02 | `test_status_is_due_today_on_the_due_date` | FR-10 | pass |
| UT-03 | `test_status_is_due_tomorrow_one_day_before` | FR-10 | pass |
| UT-04 | `test_status_counts_days_when_two_or_more_left` | FR-10 | pass |
| UT-05 | `test_status_refuses_a_deadline_without_a_date` (invalid) | FR-10 | pass |
| UT-06 | `test_status_refuses_a_missing_today` (invalid) | FR-10 | pass |
| UT-07 | `test_this_week_lists_today_to_sunday_earliest_first` | FR-01 | pass |
| UT-08 | `test_this_week_includes_sunday_and_excludes_next_monday` (boundaries) | FR-01 | pass |
| UT-09 | `test_this_week_leaves_out_passed_deadlines` | FR-01, FR-10 | pass |
| UT-10 | `test_by_category_keeps_only_that_category` | FR-06 | pass |
| UT-11 | `test_by_category_refuses_an_unknown_category` (invalid) | FR-06 | pass |
| UT-12 | `test_description_has_one_to_twelve_words` — 0, 1, 12, 13 words (4 cases) | FR-03 | pass |
| UT-13 | `test_report_accepts_a_plain_sentence` | FR-08 | pass |

**16 unit test cases (13 functions, UT-12 has 4 cases), all passing.**

---

## 3. Coverage

Output of the one command (pytest-cov, branch coverage on):

```
Name                      Stmts   Miss Branch BrPart  Cover   Missing
---------------------------------------------------------------------
backontrack/__init__.py       0      0      0      0   100%
backontrack/rules.py         41      0     16      0   100%
---------------------------------------------------------------------
TOTAL                        41      0     16      0   100%
32 passed
```

**Statement coverage:** 41 of 41 = **100 %** · **Branch coverage:** 16 of 16 outcomes = **100 %** · **Uncovered lines:** none.

**Why 100 % is not the end:** coverage was already 100 % *before* defect #1 (section 6) was found. Every line of `check_report` had run, but no test used a date written with spaces. Coverage showed nothing was untested; it could not show that a test was missing an important input.

---

## 4. Black-box tables

Run as tests in `tests/test_blackbox.py`; actual results are the test output.

### Table 1 · UC-01 View this week's deadlines (FR-10) — input: days from today to the due date

Partitions: **invalid** (no date) · **passed** (≤ −1) · **due today** (0) · **due tomorrow** (1) · **due in n days** (≥ 2). Boundaries: −1 | 0 | 1 | 2.

| ID | Input | Partition | Expected | Actual | Status |
|---|---|---|---|---|---|
| BB-01 | −1 day | passed (boundary) | "passed" | "passed" | pass |
| BB-02 | 0 days | due today (boundary) | "due today" | "due today" | pass |
| BB-03 | 1 day | due tomorrow (boundary) | "due tomorrow" | "due tomorrow" | pass |
| BB-04 | 2 days | due in n days (boundary) | "due in 2 days" | "due in 2 days" | pass |
| BB-05 | 30 days | due in n days (typical) | "due in 30 days" | "due in 30 days" | pass |
| BB-06 | no date | invalid | refused (error) | refused (ValueError) | pass |

### Table 2 · UC-05 Report a mistake (FR-08) — input: the report text

Partitions: **invalid — empty** (0 characters after trimming spaces) · **valid** (1–500 characters, no contact details) · **invalid — too long** (≥ 501) · **invalid — contains contact details** (email or phone). Boundaries: 0 | 1 and 500 | 501.

| ID | Input | Partition | Expected | Actual | Status |
|---|---|---|---|---|---|
| BB-07 | "" (0 characters) | empty (boundary) | refused | refused | pass |
| BB-08 | "   " (spaces only) | empty | refused | refused | pass |
| BB-09 | "x" (1 character) | valid (boundary) | accepted | accepted | pass |
| BB-10 | 500 characters | valid (boundary) | accepted | accepted | pass |
| BB-11 | 501 characters | too long (boundary) | refused | refused | pass |
| BB-12 | text with *alex.example@mail.test* | contact details | refused | refused | pass |
| BB-13 | text with *+371 2000 0000* | contact details | refused | refused | pass |
| BB-14 | "The aid renewal date moved to 30 October." | valid (typical) | accepted | accepted | pass |
| BB-15 | "The correct date is 2026 10 30" | valid | accepted | **refused** in the first version → accepted after the fix | pass (was **fail**, defect #1) |
| BB-16 | "My number is 20000000" | contact details | refused | refused | pass |

---

## 5. White-box: flow graph and V(G) of `deadline_status`

`deadline_status` has the most decisions in the code. The compound condition `due is None or today is None` is split into two nodes.

```mermaid
flowchart TD
    N1{"1 · due is None?"}
    N2{"2 · today is None?"}
    N3["3 · raise ValueError"]
    N4["4 · days = due - today"]
    N5{"5 · days < 0?"}
    N6["6 · return passed"]
    N7{"7 · days == 0?"}
    N8["8 · return due today"]
    N9{"9 · days == 1?"}
    N10["10 · return due tomorrow"]
    N11["11 · return due in n days"]
    N12(["12 · exit"])
    N1 -- yes --> N3
    N1 -- no --> N2
    N2 -- yes --> N3
    N2 -- no --> N4
    N3 --> N12
    N4 --> N5
    N5 -- yes --> N6
    N5 -- no --> N7
    N6 --> N12
    N7 -- yes --> N8
    N7 -- no --> N9
    N8 --> N12
    N9 -- yes --> N10
    N9 -- no --> N11
    N10 --> N12
    N11 --> N12
```

**V(G) three ways**
- **E − N + 2** = 16 edges − 12 nodes + 2 = **6**
- **Decisions + 1** = 5 decisions (nodes 1, 2, 5, 7, 9) + 1 = **6**
- **Regions** = 5 enclosed regions + 1 outer region = **6**

All three agree: **V(G) = 6**, so six basis paths.

| Basis path | Nodes | Covered by |
|---|---|---|
| P1 | 1 → 3 → 12 | UT-05, BB-06 |
| P2 | 1 → 2 → 3 → 12 | UT-06 |
| P3 | 1 → 2 → 4 → 5 → 6 → 12 | UT-01, BB-01 |
| P4 | 1 → 2 → 4 → 5 → 7 → 8 → 12 | UT-02, BB-02 |
| P5 | 1 → 2 → 4 → 5 → 7 → 9 → 10 → 12 | UT-03, BB-03 |
| P6 | 1 → 2 → 4 → 5 → 7 → 9 → 11 → 12 | UT-04, BB-04, BB-05 |

---

## 6. Defects

| # | Title | Steps | Expected | Actual | Severity | Priority | Status |
|---|---|---|---|---|---|---|---|
| 1 | A date written with spaces is refused as a phone number | Report a mistake with the text "The correct date is 2026 10 30" | Report accepted | Refused: "Personal details are not needed" | Medium — the learner can rewrite the date, but the report is blocked | High — it blocks the one thing a report is for: correcting a date | **Fixed.** The phone pattern now needs "+" or groups of at least 3 digits; BB-15 and BB-16 added as regression tests. |

Recorded as GitHub Issue #1 with labels `bug`, `severity: medium`, `priority: high`, and closed by the fix commit.

**Defect density** = defects ÷ KLOC = 1 ÷ (73 lines ÷ 1,000) = 1 ÷ 0.073 = **13.7 defects per thousand lines** (lines counted with `wc -l backontrack/rules.py`).

---

## 7. Traceability — the Brick 5 matrix with its test column

| FR | User story | Use case | Test |
|---|---|---|---|
| FR-01 | US-01 | UC-01 | UT-07, UT-08, UT-09 |
| FR-02 | US-02 | UC-02 | planned: system test, 8 Dec |
| FR-03 | US-03 | UC-01, UC-02 | UT-12 |
| FR-04 | US-04 | UC-04 | planned: system test, 8 Dec |
| FR-05 | US-04 | UC-04 | planned: system test, 8 Dec |
| FR-06 | US-05 | UC-03 | UT-10, UT-11 |
| FR-07 | US-06 | UC-01 | planned: system test, 8 Dec |
| FR-08 | US-07 | UC-05 | UT-13, BB-07 – BB-16 |
| FR-09 | US-08 | UC-06 | planned: integration test, 1 Dec |
| FR-10 | US-01 | UC-01 | UT-01 – UT-06, UT-09, BB-01 – BB-06 |
| FR-11 | US-08 | UC-07 | planned: integration test, 1 Dec |

**Bricks 3, 5 and 7 side by side:** they describe the same product and stay inside the Brick 3 scope; the code implements increment 1 only. **One inconsistency fixed:** Brick 5's UC-05 refused an empty report but set no upper limit, so "too long" had no rule to test. The code and Table 2 now use a limit of 500 characters, and that is the rule for UC-05's alternative flow 3a.

---

## 8. The numbers

| Measure | Value |
|---|---|
| Tests passing / total | 32 / 32 (16 unit cases + 16 black-box cases) |
| Statement coverage | 41 / 41 = 100 % |
| Branch coverage | 16 / 16 = 100 % |
| V(G) of `deadline_status` | 6 (16 − 12 + 2 = 5 + 1 = 6 regions) |
| Lines of code (`rules.py`) | 73 |
| Defects found | 1 (fixed) |
| Defect density | 1 ÷ 0.073 KLOC = 13.7 per KLOC |
