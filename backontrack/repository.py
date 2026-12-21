"""Stores the deadline list in one JSON data file (NFR-05: change a date with no code change)."""
import json
from datetime import date
from pathlib import Path
from backontrack.rules import Deadline


class JsonDeadlineRepository:
    def __init__(self, path):
        self.path = Path(path)

    def load_term(self):
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        start, end = date.fromisoformat(raw["term_start"]), date.fromisoformat(raw["term_end"])
        return start, end

    def load(self):
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        return [Deadline(d["title"], date.fromisoformat(d["due"]), d["category"], d["description"],
                         d["next_step"], d["source_url"],
                         date.fromisoformat(d["last_checked"]) if d.get("last_checked") else None)
                for d in raw["deadlines"]]

    def save(self, deadlines):
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        raw["deadlines"] = [{"title": d.title, "due": d.due.isoformat(), "category": d.category,
                             "description": d.description, "next_step": d.next_step,
                             "source_url": d.source_url,
                             "last_checked": d.last_checked.isoformat() if d.last_checked else None}
                            for d in deadlines]
        self.path.write_text(json.dumps(raw, indent=2, ensure_ascii=False), encoding="utf-8")

    def get(self, title):
        return next((d for d in self.load() if d.title == title), None)
