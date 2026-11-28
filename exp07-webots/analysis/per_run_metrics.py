"""Per-run metrics for every recorded Webots run (same definitions as tools/sweep.py).

  python3 analysis/per_run_metrics.py     -> sweep/per_run_metrics.csv

path_m      mean path length per robot (m)
speed_mps   path_m divided by the logged run duration (m/s)
stuck_pct   worst robot: % of samples with speed < 1 cm/s
coverage_pct % of grid cells visited by any robot (10 cm swarm, 50 cm Pioneer)
"""
import csv, math, os, re
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(HERE, "runs")
OUT = os.path.join(HERE, "sweep", "per_run_metrics.csv")
GRID = {"swarm": (0.8, 0.1), "pioneer": (4.0, 0.5)}


def metrics(path, world):
    half, cell = GRID[world]
    n = int(round(2 * half / cell))
    tracks = defaultdict(list)
    with open(path) as f:
        for r in csv.DictReader(f):
            tracks[r["robot"]].append((float(r["t"]), float(r["x"]), float(r["y"])))
    visited, lengths, stucks, dur = set(), [], [], 0.0
    for p in tracks.values():
        L = s = 0
        for (t0, x0, y0), (t1, x1, y1) in zip(p, p[1:]):
            d = math.hypot(x1 - x0, y1 - y0)
            L += d
            s += d / max(t1 - t0, 1e-9) < 0.01
        for _, x, y in p:
            visited.add((min(n - 1, int((x + half) / cell)), min(n - 1, int((y + half) / cell))))
        lengths.append(L)
        stucks.append(100 * s / max(len(p) - 1, 1))
        dur = max(dur, p[-1][0] - p[0][0])
    path_m = sum(lengths) / len(lengths)
    return path_m, path_m / dur, max(stucks), 100 * len(visited) / n ** 2


rows = []
for fn in sorted(os.listdir(RUNS)):
    m = re.match(r"sweep_(swarm|pioneer)_(.+)_r(\d+)\.csv$", fn)
    if not m:
        continue
    world, setting, rep = m.groups()
    p, v, s, c = metrics(os.path.join(RUNS, fn), world)
    rows.append({"world": world, "setting": setting, "rep": int(rep), "path_m": round(p, 2),
                 "speed_mps": round(v, 4), "stuck_pct": round(s, 1), "coverage_pct": round(c, 1)})
rows.sort(key=lambda r: (r["world"], r["setting"], r["rep"]))
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print("wrote", OUT)
for r in rows:
    print(r)
