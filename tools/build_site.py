"""Builds site/index.html from data/deadlines.json for a given day (default: today)."""
import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from backontrack.controller import DeadlineController
from backontrack.repository import JsonDeadlineRepository

day = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
out = Path("site"); out.mkdir(exist_ok=True)
html = DeadlineController(JsonDeadlineRepository("data/deadlines.json")).this_week_page(day)
(out / "index.html").write_text(html, encoding="utf-8")
print(f"site/index.html built for {day}")
