"""Unit tests (UT-nn). Fictional data only."""
from datetime import date
import pytest
from backontrack.rules import (Deadline, deadline_status, this_week, by_category,
                               description_ok, check_report)

MON = date(2026, 10, 19)   # a Monday


def dl(title, due, category="aid"):
    return Deadline(title, due, category, "Renew your aid for next year",
                    "Keep the confirmation email", "https://example.edu/aid")


# UT-01 · FR-10
def test_status_is_passed_one_day_after_due():
    assert deadline_status(date(2026, 10, 18), MON) == "passed"

# UT-02 · FR-10
def test_status_is_due_today_on_the_due_date():
    assert deadline_status(MON, MON) == "due today"

# UT-03 · FR-10
def test_status_is_due_tomorrow_one_day_before():
    assert deadline_status(date(2026, 10, 20), MON) == "due tomorrow"

# UT-04 · FR-10
def test_status_counts_days_when_two_or_more_left():
    assert deadline_status(date(2026, 10, 24), MON) == "due in 5 days"

# UT-05 · FR-10 (invalid input)
def test_status_refuses_a_deadline_without_a_date():
    with pytest.raises(ValueError):
        deadline_status(None, MON)

# UT-06 · FR-10 (invalid input, second condition)
def test_status_refuses_a_missing_today():
    with pytest.raises(ValueError):
        deadline_status(MON, None)

# UT-07 · FR-01
def test_this_week_lists_today_to_sunday_earliest_first():
    items = [dl("Late", date(2026, 10, 25)), dl("Early", date(2026, 10, 21)), dl("Today", MON)]
    assert [d.title for d in this_week(items, MON)] == ["Today", "Early", "Late"]

# UT-08 · FR-01 boundaries: Sunday in, next Monday out
def test_this_week_includes_sunday_and_excludes_next_monday():
    items = [dl("Sun", date(2026, 10, 25)), dl("NextMon", date(2026, 10, 26))]
    assert [d.title for d in this_week(items, MON)] == ["Sun"]

# UT-09 · FR-10: a passed deadline leaves the list
def test_this_week_leaves_out_passed_deadlines():
    wed = date(2026, 10, 21)
    items = [dl("Mon", MON), dl("Fri", date(2026, 10, 23))]
    assert [d.title for d in this_week(items, wed)] == ["Fri"]

# UT-10 · FR-06
def test_by_category_keeps_only_that_category():
    items = [dl("A", MON, "aid"), dl("R", MON, "reimbursement")]
    assert [d.title for d in by_category(items, "reimbursement")] == ["R"]

# UT-11 · FR-06 (invalid input)
def test_by_category_refuses_an_unknown_category():
    with pytest.raises(ValueError):
        by_category([], "parking")

# UT-12 · FR-03 boundaries
@pytest.mark.parametrize("words, ok", [(0, False), (1, True), (12, True), (13, False)])
def test_description_has_one_to_twelve_words(words, ok):
    assert description_ok(" ".join(["word"] * words)) is ok

# UT-13 · FR-08
def test_report_accepts_a_plain_sentence():
    assert check_report("The aid renewal date changed to 30 October.")[0] is True
