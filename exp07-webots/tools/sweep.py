"""Parameter sweep for both worlds: each setting is run REPS times and averaged.

  python3 tools/sweep.py            # runs everything, writes analysis/sweep/summary.csv
  python3 tools/sweep.py --reps 5

Already-finished runs (CSV present) are skipped, so the sweep can be resumed.
"""
import argparse, csv, math, os, statistics, subprocess, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(ROOT, "analysis", "runs")
OUT = os.path.join(ROOT, "analysis", "sweep")
GRID = {"swarm": (0.8, 0.1), "pioneer": (4.0, 0.5)}
SECONDS = {"swarm": 120, "pioneer": 180}
SETTINGS = {
    "swarm": [None, "cruise=0.2", "cruise=0.9", "gain=1", "gain=10", "speed=0.5", "noise=0.3"],
    "pioneer": [None, "bubble=0.15", "bubble=0.9", "lookahead=1.2", "lookahead=5",
                "k_turn=0.5", "k_turn=6", "max_v=1.2", "stop=0.8"],
}


def metrics(path, world):
    half, cell = GRID[world]
    n = int(round(2 * half / cell))
    tracks = defaultdict(list)
    with open(path) as f:
        for r in csv.DictReader(f):
            tracks[r["robot"]].append((float(r["t"]), float(r["x"]), float(r["y"])))
    visited, lengths, stucks = set(), [], []
    for p in tracks.values():
        L = s = 0
        for (t0, x0, y0), (t1, x1, y1) in zip(p, p[1:]):
            d = math.hypot(x1 - x0, y1 - y0); L += d
            s += d / max(t1 - t0, 1e-9) < 0.01
        for _, x, y in p:
            visited.add((min(n-1, int((x+half)/cell)), min(n-1, int((y+half)/cell))))
        lengths.append(L); stucks.append(100 * s / max(len(p)-1, 1))
    return statistics.mean(lengths), max(stucks), 100 * len(visited) / n**2


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--world", choices=list(SETTINGS)); ap.add_argument("--settings", nargs="*")
    ap.add_argument("--out", default="summary.csv")
    a = ap.parse_args(); reps = a.reps
    settings_map = {a.world: [None if x == "default" else x for x in a.settings]} if a.world else SETTINGS
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for world, settings in settings_map.items():
        for s in settings:
            label = s.replace("=", "-") if s else "default"
            per = []
            for r in range(1, reps + 1):
                name = f"sweep_{world}_{label}_r{r}"
                path = os.path.join(RUNS, name + ".csv")
                if not os.path.exists(path):
                    cmd = [sys.executable, os.path.join(ROOT, "tools", "run_experiment.py"), world,
                           "--seconds", str(SECONDS[world]), "--name", name] + (["--set", s] if s else [])
                    subprocess.run(cmd, capture_output=True, text=True)
                if not os.path.exists(path):
                    print(f"FAILED {name}", flush=True); continue
                m = metrics(path, world); per.append(m)
                print(f"{world:8} {label:15} rep {r}: path {m[0]:6.2f} m  worst stuck {m[1]:5.1f}%  coverage {m[2]:4.0f}%", flush=True)
            if per:
                col = list(zip(*per))
                rows.append({"world": world, "setting": label, "reps": len(per),
                             "mean_path_m": round(statistics.mean(col[0]), 2),
                             "worst_stuck_pct": round(statistics.mean(col[1]), 1),
                             "worst_stuck_max_pct": round(max(col[1]), 1),
                             "coverage_pct": round(statistics.mean(col[2]), 1),
                             "coverage_sd": round(statistics.stdev(col[2]), 1) if len(per) > 1 else 0.0})
    with open(os.path.join(OUT, a.out), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("wrote", os.path.join(OUT, a.out))


if __name__ == "__main__":
    main()
