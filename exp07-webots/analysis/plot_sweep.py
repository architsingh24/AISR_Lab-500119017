"""Bar charts of the parameter sweep: coverage and worst-robot stuck time per setting.

  python analysis/plot_sweep.py      -> analysis/sweep/sweep_swarm.png, sweep_pioneer.png
"""
import csv, os
import matplotlib.pyplot as plt

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sweep")
rows = list(csv.DictReader(open(os.path.join(HERE, "summary.csv"))))

for world, cell in (("swarm", "10 cm"), ("pioneer", "50 cm")):
    rs = [r for r in rows if r["world"] == world]
    labels = [r["setting"].replace("-", "=", 1) for r in rs]
    x = range(len(rs))
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(13, 3.6))
    a1.bar(x, [float(r["coverage_pct"]) for r in rs], yerr=[float(r["coverage_sd"]) for r in rs],
           color=["0.25" if l == "default" else "0.65" for l in labels], capsize=3)
    a1.set_ylabel(f"coverage (% of {cell} cells)"); a1.set_ylim(0, 100)
    a2.bar(x, [float(r["mean_path_m"]) for r in rs], color="0.55")
    a2.set_ylabel("mean path per robot (m)")
    a3.bar(x, [float(r["worst_stuck_pct"]) for r in rs], color="0.4")
    a3.set_ylabel("worst-robot stuck time (%)")
    for a in (a1, a2, a3):
        a.set_xticks(list(x)); a.set_xticklabels(labels, rotation=45, ha="right", fontsize=8)
        a.grid(axis="y", alpha=0.35)
    fig.suptitle(f"{world}: mean of {rs[0]['reps']} runs per setting", fontsize=10)
    plt.tight_layout()
    out = os.path.join(HERE, f"sweep_{world}.png")
    plt.savefig(out, dpi=200); print("wrote", out)
