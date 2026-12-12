"""Check the public snapshot using only the Python standard library."""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "docs"


def load_assignment(file, field):
    text = (ROOT / file).read_text(encoding="utf8")
    value = re.search(r"const " + field + r"\s*=\s*", text)
    return json.JSONDecoder().raw_decode(text[value.end():])[0]


roads = load_assignment("atlas.js", "atlas")
traffic = load_assignment("traffic.js", "trafficSections")
rates = load_assignment("segments.js", "corridorSections")
base = load_assignment("segments.js", "corridorReferenceRate")
hours = load_assignment("time-lens.js", "counts")
assert len(hours) == 24 and sum(hours) == 1808 and max(hours) == hours[17] == 159
assert len(traffic) == 172 and sum(s["town"] != "Windham" for s in traffic) == 160
local = [s for s in traffic if s["town"] == "Mansfield"]
assert len(local) == 118
miles = {}
for s in local:
    years = zip(s["vol"], [365, 365, 365, 366])
    length = s["end"] - s["start"]
    miles[s["start"], s["end"]] = length * sum(v*d for v, d in years)
assert round(sum(miles.values())) == 159124715
assert math.isclose(base, 250e6 / sum(miles.values()), rel_tol=1e-7)
edges = {tuple(sorted((a, b))) for ids, name, *_ in roads["ways"]
         if name == "Storrs Road" for a, b in zip(ids, ids[1:])}
assert len(rates) == 41
for s in rates:
    span = tuple(map(float, re.findall(r"\d+\.\d+", s["label"])))
    assert round(miles[span]) == s["vmt4"]
    assert s["years"] >= 2 and s["total"] >= 3
    assert math.isclose(s["rate"], 1e6*s["matched4"]/miles[span], rel_tol=1e-7)
    assert s["keys"] and all(tuple(map(int, k.split(","))) in edges for k in s["keys"])
print("Verified 24 hours, 118 exposures and 41 displayed sections.")
