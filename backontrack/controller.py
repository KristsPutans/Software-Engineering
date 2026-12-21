"""What the pages call: joins the rules, the repository and the report sender."""
from dataclasses import replace
from html import escape
from backontrack import rules


class DeadlineController:
    def __init__(self, repository, sender=None):
        self.repo = repository
        self.sender = sender

    def _row(self, d, today):
        return {"title": d.title, "due": d.due.isoformat(), "status": rules.deadline_status(d.due, today),
                "description": d.description, "next_step": d.next_step, "source": d.source_url,
                "checked": d.last_checked.isoformat() if d.last_checked else "not yet checked"}

    def this_week(self, today):                        # UC-01 / FR-01, FR-10
        return [self._row(d, today) for d in rules.this_week(self.repo.load(), today)]

    def whole_term(self, today):                       # UC-02 / FR-02
        return [self._row(d, today) for d in sorted(self.repo.load(), key=lambda d: d.due)]

    def next_after_this_week(self, today):             # UC-01 alternative 2a
        _, sunday = rules.week_bounds(today)
        later = sorted((d for d in self.repo.load() if d.due > sunday), key=lambda d: d.due)
        return self._row(later[0], today) if later else None

    def this_week_page(self, today):
        rows = self.this_week(today)
        if not rows:
            nxt = self.next_after_this_week(today)
            body = "<p>Nothing due this week.</p>"
            if nxt:
                body += f"<p>Next: {escape(nxt['title'])} on {nxt['due']}</p>"
        else:
            body = "<ul>" + "".join(
                f"<li><b>{escape(r['title'])}</b> - {r['status']}<br>{escape(r['description'])}"
                f"<br>Next step: {escape(r['next_step'])}<br>Checked on {r['checked']} - "
                f"<a href=\"{escape(r['source'])}\">source</a></li>" for r in rows) + "</ul>"
        return ("<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\">"
                "<meta name=\"viewport\" content=\"width=device-width\"><title>BackOnTrack</title></head><body>"
                "<p>Student project - not an official university page. Always confirm with the office.</p>"
                f"<h1>Due this week</h1>{body}</body></html>")

    def report_mistake(self, title, text):             # UC-05 / FR-08
        ok, message = rules.check_report(text)
        if not ok:
            return False, message
        try:
            self.sender.send({"deadline": title, "text": text.strip()})
        except ConnectionError:
            return False, "Your report was not sent. Please try again later."
        return True, message

    def update_deadline(self, current_title, today, **changes):  # UC-06 / FR-09, FR-11
        start, end = self.repo.load_term()
        deadlines = self.repo.load()
        for i, d in enumerate(deadlines):
            if d.title == current_title:
                new = replace(d, last_checked=today, **changes)
                problems = rules.validate_deadline(new, start, end)
                if problems:
                    return problems
                deadlines[i] = new
                self.repo.save(deadlines)
                return []
        return [f"{current_title}: not found"]
