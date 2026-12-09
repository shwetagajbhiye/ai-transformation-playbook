"""Toy event-log analysis; Python 3 standard library only. No external access."""
import csv
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from statistics import median
import math

path = Path(__file__).with_name("synthetic-events.csv")
cases = defaultdict(list)
seen = set()
with path.open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        assert row["event_id"] not in seen, "Duplicate event"
        seen.add(row["event_id"])
        cases[row["case_id"]].append((datetime.fromisoformat(row["timestamp_utc"]), row["event_id"], row["activity"]))
variants, edges, elapsed = Counter(), Counter(), []
rework = 0
for case, events in sorted(cases.items()):
    events.sort()
    activities = tuple(e[2] for e in events)
    variants[activities] += 1
    edges.update(zip(activities, activities[1:]))
    rework += activities.count("Investigated") > 1
    if activities[0] == "Exception opened" and activities[-1] == "Closed":
        elapsed.append((events[-1][0] - events[0][0]).total_seconds() / 3600)
assert elapsed, "No completed cases"
print(f"Cases: {len(cases)}; events: {len(seen)}; completed: {len(elapsed)}")
print(f"Median elapsed hours: {median(elapsed):g}; P90 nearest rank: {sorted(elapsed)[math.ceil(.9 * len(elapsed)) - 1]:g}")
print(f"Repeated investigation: {rework}/{len(cases)}")
print("Variants:")
for variant, count in variants.most_common(): print(f"{count}: {' -> '.join(variant)}")
print("Directly follows:")
for edge, count in edges.most_common(): print(f"{edge[0]} -> {edge[1]}: {count}")
