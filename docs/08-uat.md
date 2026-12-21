# Block 8 — User Acceptance Test · BackOnTrack v0.8.0

**Product owner:** Krists Putans (working alone) · **Version under test:** 0.8.0 · **Data:** fictional only (`data/deadlines.json`)

## Status

**Not yet run.** I work alone, and no partner team tested BackOnTrack. A user acceptance test run by the person who built the product does not count, so the verdicts below stay empty until people outside the project try it. This is recorded as an open item in `docs/08-test-report.md` (exit criterion "NFR-03 met": not met).

## How to run it (10 minutes, one tester at a time)

1. Build the page for Monday 19 October 2026: `python tools/build_site.py 2026-10-19`, then open `site/index.html` on a phone.
2. Give the tester the scenarios below, one at a time. No code and no menu paths.
3. Observe silently and take notes. Do not help.
4. The tester gives each scenario **Accepted**, or **Not accepted** and says what they expected. Every "Not accepted" becomes a GitHub Issue.

## Scenarios (user language)

| # | Scenario | Source |
|---|---|---|
| UAT-1 | It is Monday evening after work. Find out which university deadline you must deal with first this week, and by which day. | UC-01 · FR-01, FR-10 · NFR-03 (under 30 seconds) |
| UAT-2 | You are not sure the date you just found is right. Find out when someone last checked it and where it comes from. | UC-04 · FR-04, FR-05 |
| UAT-3 | You think one of the dates is wrong. Tell the people who run the page, without giving your name or contact details. | UC-05 · FR-08, NFR-02 |

## Verdicts

| # | Tester (role only) | Verdict | What they expected (if not accepted) | Issue |
|---|---|---|---|---|
| UAT-1 | | | | |
| UAT-2 | | | | |
| UAT-3 | | | | |
