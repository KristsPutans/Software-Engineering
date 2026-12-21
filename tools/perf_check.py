"""NFR-01 indication: time to load 60 deadlines and build the 'This week' page, N runs."""
import argparse, json, statistics, sys, tempfile, time
from datetime import date, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from backontrack.controller import DeadlineController
from backontrack.repository import JsonDeadlineRepository

ap = argparse.ArgumentParser()
ap.add_argument("--deadlines", type=int, default=60)
ap.add_argument("--runs", type=int, default=30)
ap.add_argument("--limit", type=float, default=3.0)
a = ap.parse_args()
today = date(2026, 10, 19)
data = {"term": "Perf", "term_start": "2026-09-01", "term_end": "2026-12-20", "deadlines": [
    {"title": f"Deadline {i}", "due": (today + timedelta(days=i % 60)).isoformat(), "category": "aid",
     "description": "Fictional deadline for timing", "next_step": "None", "source_url": "https://example.edu",
     "last_checked": "2026-10-19"} for i in range(a.deadlines)]}
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "deadlines.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    ctrl = DeadlineController(JsonDeadlineRepository(path))
    times = []
    for _ in range(a.runs):
        t = time.perf_counter(); ctrl.this_week_page(today); times.append(time.perf_counter() - t)
times.sort()
p95 = times[max(0, int(round(0.95 * len(times))) - 1)]
verdict = "PASS" if p95 < a.limit else "FAIL"
print(f"deadlines={a.deadlines} runs={a.runs} median={statistics.median(times):.4f} s "
      f"p95={p95:.4f} s max={times[-1]:.4f} s limit={a.limit} s -> {verdict} (indication only)")
sys.exit(0 if verdict == "PASS" else 1)
