# Block 8 — Test Report · BackOnTrack v0.8.0

**Author:** Krists Putans (working alone) · **Version:** 0.8.0 (tags `v0.8.0` and `block8`) · **Date:** 21 December 2026 · **Data:** fictional only

**Pipeline:** GitHub Actions, `.github/workflows/ci.yml`. It runs on every push and pull request (Ubuntu, Python 3.13) and enforces two gates: all tests pass, and statement coverage is at least 85 %. The run of the tagged commit is at <https://github.com/KristsPutans/Software-Engineering/actions>.

**AI use:** Claude (Anthropic) was used to draft the code, tests and documents of this Block. I ran the tests locally, and the pipeline runs them on every push.

> Note on tool versions: the lab names `actions/checkout` v7 and `actions/setup-python` v7. The pipeline uses v4 and v5, the major versions I could confirm exist, and the pipeline pins Python 3.13.

---

## 1. Results by test level

| Level | Where | Count | Passed | Traces to |
|---|---|---|---|---|
| Unit | `tests/test_rules.py` | 16 | 16 | FR-01, FR-03, FR-06, FR-08, FR-10 |
| Black-box | `tests/test_blackbox.py` | 16 | 16 | UC-01, UC-05 |
| Integration | `tests/integration/test_controller_repository.py` | 4 | 4 | FR-01, FR-04, FR-09, FR-11 |
| System | `tests/system/test_use_cases.py` | 5 | 5 | UC-01, UC-05, UC-06 |
| User acceptance | `docs/08-uat.md` | 3 scenarios | **not yet run** | UC-01, UC-04, UC-05 |
| Performance | `tools/perf_check.py` | 1 | 1 (indication) | NFR-01 |
| **Total automated** | | **41** | **41** | |

### Integration tests

Real parts: **DeadlineController → rules → JsonDeadlineRepository** (a real JSON file in a temporary folder). Only the e-mail service is a stub, because it is outside my control; the docstring of each test file says so.

| ID | What it checks | Source |
|---|---|---|
| IT-01 | A changed date and the new check date are written to the data file. | UC-06 main flow · FR-09, FR-11 |
| IT-02 | A date outside the term is refused and the data file stays unchanged. | UC-06 alt. 3b · FR-09 |
| IT-03 | Rows read from the file carry the status and the check date. | UC-01 · FR-01, FR-04 |
| IT-04 | Renaming a deadline is written to the data file (regression test, defect #2). | UC-06 · FR-09 |

### System tests (automated through the page the product builds)

| ID | Use case / requirement | Steps (short) | Expected result | Result |
|---|---|---|---|---|
| ST-01 | UC-01 main flow · FR-01, FR-03, FR-04, FR-05, FR-07, FR-10 | Open the page on Mon 19 Oct | "Aid renewal — due in 4 days" with description, next step, "Checked on 2026-10-19", source link and the "not official" banner; November deadline not shown | pass |
| ST-02 | UC-01 alt. 2a · FR-01 | Open the page on Mon 26 Oct | "Nothing due this week." and "Next: Spring registration opens on 2026-11-09" | pass |
| ST-03 | UC-05 main flow · FR-08, NFR-02 | Report "The date moved to 30 October." on Aid renewal | Thank-you message; the maintainer receives only the deadline and the text | pass |
| ST-04 | UC-05 alt. 4a · FR-08 | Report while the mail service is down | "Your report was not sent" | pass |
| ST-05 | UC-06 alt. 3a · FR-09 | Change a deadline so its next step is empty | "Aid renewal: missing next_step"; data file unchanged | pass |

### Performance (one row)

| Requirement | Load | Environment | Measured | Verdict |
|---|---|---|---|---|
| NFR-01: list readable within 3 s for up to 60 deadlines | 60 deadlines, 30 runs of "load data file + build This-week page" | GitHub Actions runner (Ubuntu, Python 3.13); also my laptop | median 0.0001 s · p95 0.0001 s · max 0.0002 s | **PASS — indication only.** It measures the product's own work, not the 4G network; the network part is checked by stopwatch on a phone in the system test of 15 Dec. |

---

## 2. Coverage (pipeline run)

Statements 120 / 124 = **96.8 %** · Branches 27 / 32 = **84.4 %** · Gate: ≥ 85 % statements — **passed**.

Not covered: `whole_term` (FR-02; planned as a manual system test on the deployed page), `report_mistake` with invalid text through the controller (the rule is covered by BB-07 to BB-16), "deadline not found" in `update_deadline`, and the "unknown category" line of `validate_deadline`.

---

## 3. Defects

| Issue | Title | Severity | Priority | Maintenance type | Found by | Status |
|---|---|---|---|---|---|---|
| #1 | A date written with spaces is refused as a phone number | minor | 1 | corrective | BB-15 (Block 7) | closed — fixed, BB-15 and BB-16 added |
| #2 | Renaming a deadline stops with TypeError | major | 2 | corrective | exploratory check of UC-06 (Block 8) | closed — fixed, IT-04 added |

Labels on each issue: `bug`, `severity: …`, `priority: …`, `maintenance: corrective`.

**Defect density** = defects found ÷ size in thousands of lines = 2 ÷ (190 lines of `backontrack/` ÷ 1,000) = 2 ÷ 0.19 = **10.5 defects per thousand lines** (Blocks 7–8; lines counted with `wc -l backontrack/*.py`).

---

## 4. Exit criteria (from Test Plan v1, Brick 7)

| Criterion | Met? | Evidence |
|---|---|---|
| All tests pass | **Met** | 41 / 41 in the pipeline run of the tagged commit. |
| Statement coverage ≥ 85 % and branch coverage ≥ 80 % | **Met** | 96.8 % and 84.4 % (section 2). |
| No open defect of high severity | **Met** | #1 and #2 are closed (section 3). |
| NFR-01 met | **Met (indication)** | p95 0.0001 s against 3 s, without the network (section 1). |
| NFR-03 met (first-time learner finds this week's first deadline in under 30 s) | **Not met** | The user acceptance test has not been run by people outside the project (`docs/08-uat.md`). |

**Verdict:** v0.8.0 is a good baseline for the code, but it is **not accepted for release to learners** until the user acceptance test has three verdicts.

---

## 5. Traceability — test column after Block 8

| FR | Use case | Tests |
|---|---|---|
| FR-01 | UC-01 | UT-07 – UT-09 · IT-03 · ST-01, ST-02 |
| FR-02 | UC-02 | planned: manual system test on the deployed page |
| FR-03 | UC-01, UC-02 | UT-12 · ST-01 |
| FR-04 | UC-04 | IT-03 · ST-01 · UAT-2 |
| FR-05 | UC-04 | ST-01 · UAT-2 |
| FR-06 | UC-03 | UT-10, UT-11 |
| FR-07 | UC-01 | ST-01 |
| FR-08 | UC-05 | UT-13 · BB-07 – BB-16 · ST-03, ST-04 · UAT-3 |
| FR-09 | UC-06 | IT-01, IT-02, IT-04 · ST-05 |
| FR-10 | UC-01 | UT-01 – UT-06, UT-09 · BB-01 – BB-06 · ST-01 |
| FR-11 | UC-07 | IT-01 |
