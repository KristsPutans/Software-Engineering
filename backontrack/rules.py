"""Rules for BackOnTrack, kept apart from any page or screen.

Every function takes 'today' as a parameter, so tests never depend on the real date.
"""
from dataclasses import dataclass
from datetime import date, timedelta
import re

CATEGORIES = ("aid", "registration", "reimbursement")
MAX_DESCRIPTION_WORDS = 12          # FR-03
MAX_REPORT_CHARS = 500              # UC-05, alternative flow 3a
# email address | phone number: "+" or groups of 3+ digits (so a date like "2026 10 30" is not a phone) | 8+ digits
CONTACT_PATTERN = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+|\+?\d{3,}(?: \d{3,})+|\d{8,}")


@dataclass
class Deadline:
    title: str
    due: date
    category: str
    description: str
    next_step: str
    source_url: str
    last_checked: date = None        # FR-04 / FR-11


def deadline_status(due, today):
    """FR-10 / UC-01 step 2: the label shown next to a deadline."""
    if due is None or today is None:
        raise ValueError("a deadline needs a date")
    days = (due - today).days
    if days < 0:
        return "passed"
    if days == 0:
        return "due today"
    if days == 1:
        return "due tomorrow"
    return f"due in {days} days"


def week_bounds(today):
    """The Monday and Sunday of the week that contains 'today'."""
    monday = today - timedelta(days=today.weekday())
    return monday, monday + timedelta(days=6)


def this_week(deadlines, today):
    """FR-01 + FR-10: deadlines from today to Sunday, earliest first; passed ones are left out."""
    _, sunday = week_bounds(today)
    return sorted((d for d in deadlines if today <= d.due <= sunday), key=lambda d: d.due)


def by_category(deadlines, category):
    """FR-06: only the deadlines of one category."""
    if category not in CATEGORIES:
        raise ValueError(f"unknown category: {category}")
    return [d for d in deadlines if d.category == category]


def description_ok(text):
    """FR-03: a plain-language description of 1 to 12 words."""
    return 1 <= len(text.split()) <= MAX_DESCRIPTION_WORDS


def check_report(text):
    """FR-08 / UC-05: returns (ok, message) for a mistake report."""
    cleaned = text.strip()
    if not cleaned:
        return False, "Please write at least one sentence."
    if len(cleaned) > MAX_REPORT_CHARS:
        return False, f"Please keep it under {MAX_REPORT_CHARS} characters."
    if CONTACT_PATTERN.search(cleaned):
        return False, "Personal details are not needed - please remove them."
    return True, "Thank you - this will be checked within 24 hours."


REQUIRED_FIELDS = ("title", "due", "category", "description", "next_step", "source_url")


def validate_deadline(deadline, term_start, term_end):
    """UC-06 step 3: returns a list of problems; an empty list means it may be published."""
    problems = [f"{deadline.title or '(no title)'}: missing {name}"
                for name in REQUIRED_FIELDS if not getattr(deadline, name)]
    if deadline.category and deadline.category not in CATEGORIES:
        problems.append(f"{deadline.title}: unknown category {deadline.category}")
    if deadline.due and not (term_start <= deadline.due <= term_end):
        problems.append(f"{deadline.title}: date outside the term")
    return problems
