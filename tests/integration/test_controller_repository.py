"""Integration tests (IT-nn): DeadlineController -> rules -> JsonDeadlineRepository, real parts.
Only the e-mail service is replaced by a stub, because it is outside my control."""
import json
from datetime import date
from backontrack.controller import DeadlineController
from backontrack.repository import JsonDeadlineRepository

DATA = {"term": "Fall 2026", "term_start": "2026-09-01", "term_end": "2026-12-20", "deadlines": [
    {"title": "Aid renewal", "due": "2026-10-23", "category": "aid", "description": "Renew your aid",
     "next_step": "Keep the email", "source_url": "https://example.edu/aid", "last_checked": "2026-10-12"},
    {"title": "Add course", "due": "2026-10-19", "category": "registration", "description": "Last add day",
     "next_step": "Check timetable", "source_url": "https://example.edu/reg", "last_checked": None}]}


class StubSender:
    """Stub for the e-mail service (not under my control)."""
    def __init__(self):
        self.sent = []

    def send(self, report):
        self.sent.append(report)


def make_repo(tmp_path):
    path = tmp_path / "deadlines.json"
    path.write_text(json.dumps(DATA), encoding="utf-8")
    return JsonDeadlineRepository(path)


# IT-01 · FR-09, FR-11 · UC-06 main flow: a changed date is written to the data file with a new check date
def test_update_writes_new_date_and_check_date_to_the_data_file(tmp_path):
    repo = make_repo(tmp_path)
    problems = DeadlineController(repo).update_deadline("Aid renewal", date(2026, 10, 20), due=date(2026, 10, 30))
    assert problems == []
    stored = repo.get("Aid renewal")
    assert stored.due == date(2026, 10, 30)
    assert stored.last_checked == date(2026, 10, 20)


# IT-02 · FR-09 · UC-06 alternative 3b: a date outside the term is refused and the file is unchanged
def test_update_outside_the_term_leaves_the_data_file_unchanged(tmp_path):
    repo = make_repo(tmp_path)
    problems = DeadlineController(repo).update_deadline("Aid renewal", date(2026, 10, 20), due=date(2027, 1, 15))
    assert problems == ["Aid renewal: date outside the term"]
    assert repo.get("Aid renewal").due == date(2026, 10, 23)


# IT-03 · FR-01, FR-04 · UC-01: the rows read from the file carry status and check date
def test_this_week_reads_the_file_and_adds_status_and_check_date(tmp_path):
    rows = DeadlineController(make_repo(tmp_path)).this_week(date(2026, 10, 19))
    assert [(r["title"], r["status"], r["checked"]) for r in rows] == [
        ("Add course", "due today", "not yet checked"),
        ("Aid renewal", "due in 4 days", "2026-10-12")]


# IT-04 · FR-09 · regression test for defect #2: renaming a deadline crashed with TypeError
def test_rename_is_written_to_the_data_file(tmp_path):
    repo = make_repo(tmp_path)
    problems = DeadlineController(repo).update_deadline("Aid renewal", date(2026, 10, 20), title="Aid renewal 2027-28")
    assert problems == []
    assert repo.get("Aid renewal") is None
    assert repo.get("Aid renewal 2027-28").due == date(2026, 10, 23)
