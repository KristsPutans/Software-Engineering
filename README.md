# BackOnTrack

A mobile web checklist of a term's financial-aid, registration and tuition-reimbursement deadlines for adult learners on campus. Student project for CS 330 — not an official university page. All data in this repository is fictional.

**Version:** 0.8.0 · **Author:** Krists Putans

## Repository

| Path | What |
|---|---|
| `backontrack/` | The product code: rules, data repository, controller (page builder) |
| `data/deadlines.json` | The deadline list — the only file to edit when a date changes |
| `tests/` | Unit (`test_rules.py`), black-box (`test_blackbox.py`), integration (`integration/`), system (`system/`) tests |
| `tools/` | `build_site.py` (builds `site/index.html`), `perf_check.py` (NFR-01 timing) |
| `docs/` | Bricks 2, 3, 5, 7 and Block 8 documents |

## How we test

**Run everything locally** (Python 3.12 or newer):

```
python -m pip install -r requirements-dev.txt
python -m pytest --cov=backontrack --cov-branch --cov-report=term-missing
python tools/perf_check.py --deadlines 60 --runs 30 --limit 3.0
```

**Gates the pipeline enforces** (GitHub Actions, `.github/workflows/ci.yml`, on every push and pull request): every unit, black-box, integration and system test must pass, and statement coverage must stay at 85 % or more (`--cov-fail-under=85`); the performance indication must report PASS. A red pipeline means the change does not count.

**Rollback rule**
1. Which version: the last tag whose pipeline was green (now `v0.8.0`).
2. Steps: `git revert` the bad commit on `main` (or check out the last green tag), push, and confirm the pipeline is green again.
3. Who decides: the maintainer (Krists Putans), the same day a learner or a test reports the problem.

## Build the page

```
python tools/build_site.py 2026-10-19
```

writes `site/index.html` for that day (default: today).
