"""Black-box cases (BB-nn) from section 4 of docs/07-testing.md, run as tests."""
from datetime import date, timedelta
import pytest
from backontrack.rules import deadline_status, check_report

TODAY = date(2026, 10, 19)


# Table 1 · UC-01 / FR-10 · input: days from today to the due date
@pytest.mark.parametrize("case, days, expected", [
    ("BB-01", -1, "passed"),
    ("BB-02", 0, "due today"),
    ("BB-03", 1, "due tomorrow"),
    ("BB-04", 2, "due in 2 days"),
    ("BB-05", 30, "due in 30 days"),
])
def test_bb_status_by_days(case, days, expected):
    assert deadline_status(TODAY + timedelta(days=days), TODAY) == expected


def test_bb_06_no_date_is_refused():
    with pytest.raises(ValueError):
        deadline_status(None, TODAY)


# Table 2 · UC-05 / FR-08 · input: the report text
@pytest.mark.parametrize("case, text, ok", [
    ("BB-07", "", False),
    ("BB-08", "   ", False),
    ("BB-09", "x", True),
    ("BB-10", "x" * 500, True),
    ("BB-11", "x" * 501, False),
    ("BB-12", "Wrong date, write to alex.example@mail.test", False),
    ("BB-13", "Call me on +371 2000 0000 about it", False),
    ("BB-14", "The aid renewal date moved to 30 October.", True),
    ("BB-15", "The correct date is 2026 10 30", True),     # regression test for defect #1
    ("BB-16", "My number is 20000000", False),
])
def test_bb_report_text(case, text, ok):
    assert check_report(text)[0] is ok
