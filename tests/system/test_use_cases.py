"""System tests (ST-nn): the product from the user's side, through its public interface
(the page the controller builds from the real data file format). Fictional data only."""
import json
from datetime import date
import pytest
from backontrack.controller import DeadlineController
from backontrack.repository import JsonDeadlineRepository

DATA = {"term": "Fall 2026", "term_start": "2026-09-01", "term_end": "2026-12-20", "deadlines": [
    {"title": "Aid renewal", "due": "2026-10-23", "category": "aid", "description": "Renew your financial aid",
     "next_step": "Keep the confirmation email", "source_url": "https://example.edu/aid", "last_checked": "2026-10-19"},
    {"title": "Spring registration opens", "due": "2026-11-09", "category": "registration",
     "description": "First day to enrol in spring", "next_step": "Enrol in evening sections first",
     "source_url": "https://example.edu/reg", "last_checked": "2026-10-19"}]}


class StubSender:
    def __init__(self, fail=False):
        self.fail, self.sent = fail, []

    def send(self, report):
        if self.fail:
            raise ConnectionError("mail service down")
        self.sent.append(report)


@pytest.fixture
def repo(tmp_path):
    path = tmp_path / "deadlines.json"
    path.write_text(json.dumps(DATA), encoding="utf-8")
    return JsonDeadlineRepository(path)


# ST-01 · UC-01 main flow · FR-01, FR-03, FR-04, FR-05, FR-07, FR-10
def test_st01_learner_sees_this_weeks_deadline_with_all_details(repo):
    page = DeadlineController(repo).this_week_page(date(2026, 10, 19))
    for expected in ("Aid renewal", "due in 4 days", "Renew your financial aid",
                     "Next step: Keep the confirmation email", "Checked on 2026-10-19",
                     'href="https://example.edu/aid"', "not an official university page"):
        assert expected in page
    assert "Spring registration opens" not in page


# ST-02 · UC-01 alternative 2a · FR-01
def test_st02_nothing_due_this_week_shows_the_next_deadline(repo):
    page = DeadlineController(repo).this_week_page(date(2026, 10, 26))
    assert "Nothing due this week." in page
    assert "Next: Spring registration opens on 2026-11-09" in page


# ST-03 · UC-05 main flow · FR-08, NFR-02
def test_st03_report_reaches_the_maintainer_with_no_personal_data(repo):
    sender = StubSender()
    ok, message = DeadlineController(repo, sender).report_mistake("Aid renewal", "  The date moved to 30 October. ")
    assert ok and message == "Thank you - this will be checked within 24 hours."
    assert sender.sent == [{"deadline": "Aid renewal", "text": "The date moved to 30 October."}]


# ST-04 · UC-05 alternative 4a · FR-08
def test_st04_mail_service_down_tells_the_learner_it_was_not_sent(repo):
    ok, message = DeadlineController(repo, StubSender(fail=True)).report_mistake("Aid renewal", "Wrong date")
    assert not ok and "not sent" in message


# ST-05 · UC-06 alternative 3a · FR-09
def test_st05_missing_field_is_named_and_nothing_is_published(repo):
    problems = DeadlineController(repo).update_deadline("Aid renewal", date(2026, 10, 20), next_step="")
    assert problems == ["Aid renewal: missing next_step"]
    assert repo.get("Aid renewal").next_step == "Keep the confirmation email"
