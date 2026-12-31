"""Saves the public GitHub contribution calendar as JSON:  python contributions.py USER FILE

Format: {"updated": "2026-12-31", "total": 336, "start": "2025-12-28", "counts": [0, 3, ...]}
If GitHub changes its page, this stops with an error and the old file stays in use.
"""

import json
import re
import sys
from datetime import date, timedelta
from urllib.request import Request, urlopen

user, target = sys.argv[1:]
page = urlopen(Request(f"https://github.com/users/{user}/contributions",
                       headers={"User-Agent": "contribution-calendar"}), timeout=30).read().decode()

days = {}
for tag in re.findall(r"<td[^>]*ContributionCalendar-day[^>]*>", page):
    days[re.search(r'id="([^"]+)"', tag)[1]] = date.fromisoformat(re.search(r'data-date="([^"]+)"', tag)[1])
counts = {}
for cell, text in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]+)<', page):
    if cell in days:
        number = re.match(r"([\d,]+) contribution", text.strip())
        counts[days[cell]] = int(number[1].replace(",", "")) if number else 0

if len(counts) < 360 or len(counts) != len(days):
    sys.exit(f"Expected about a year of days, got {len(days)} days and {len(counts)} counts.")
start, end = min(counts), max(counts)
if (end - start).days + 1 != len(counts):
    sys.exit("Some days are missing.")

row = [counts[start + timedelta(n)] for n in range(len(counts))]
with open(target, "w", encoding="utf8") as file:
    json.dump({"updated": end.isoformat(), "total": sum(row), "start": start.isoformat(), "counts": row}, file)
print(f"{sum(row)} contributions from {start} to {end}")
