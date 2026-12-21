# Changelog

All notable changes to BackOnTrack. Format: Keep a Changelog 1.1.0 · Versions: Semantic Versioning 2.0.0.

## [0.8.0] - 2026-12-21

### Added
- A "Due this week" page that lists this week's deadlines, earliest first, with what each is for, the next step, when it was last checked and a link to the office's own page.
- When nothing is due this week, the page says so and shows the next deadline.
- Learners can report a date that looks wrong; reports carry no personal details.
- The maintainer can change or rename a deadline in one data file; every change records the date it was checked.
- Every change is tested automatically on GitHub before it counts.

### Fixed
- A date typed with spaces (for example "2026 10 30") was refused as a phone number when reporting a mistake (#1).
- Renaming a deadline stopped with an error (#2).

## [0.7.0] - 2026-12-21

### Added
- First rules: deadline status (passed, due today, due tomorrow, due in n days), this week's list, category filter, description length, mistake-report check.
