# AISR Laboratory — CSAI4014 Algorithms for Intelligent Systems and Robotics

B.Tech CSE (AI & ML), Semester VII, Autumn 2026–27, UPES Dehradun

| Field | Details |
|---|---|
| Name | Archit Singh |
| SAP ID | 500119017 |
| Batch | 4 |

## Layout

```
exp01-signals/     exp01.ipynb  figs/          Time/frequency domain, aliasing, pendulum
exp02-queens/      exp02.ipynb  figs/          n-Queens: generate-and-test vs backtracking
exp03-search/      exp03.ipynb  figs/          BFS vs DFS on a 23x35 maze
exp04-hillclimb/   exp04.ipynb  figs/          Hill climbing and random restarts on 8-Queens
exp05-rl/          exp05.ipynb  figs/          Tabular Q-learning on a 5x7 grid world
exp06-neural/      exp06.ipynb  figs/          Two-layer MLP on XOR (NumPy only)
exp07-webots/      tools/ analysis/ runs/*.csv sweep/ figs/ NOTES.md   Webots e-puck swarm + Pioneer lidar
exp08-xembody/     exp08.ipynb  results/ figs/ NOTES.md                Cross-embodiment transfer (PyBullet)
```



## Running

```bash
pip install numpy scipy matplotlib scikit-learn jupyter
jupyter notebook exp01-signals/exp01.ipynb
```

Experiment 7 needs the base project https://github.com/reshamrajs/webots-robotics-sim and
Webots; copy `tools/` and `analysis/` from `exp07-webots/` into it and follow `NOTES.md`.
Experiment 8 needs the `AISR-Cross-Embodiment-PyBullet` project (`conda env create -f environment.yml`).

## Sources

- CSAI4014 AISR Laboratory Manual (Experiments 1–6)
- github.com/reshamrajs/webots-robotics-sim — README.md, GUIDE.md (Experiment 7)
- AISR-Cross-Embodiment-PyBullet — README.md, MANUAL.md (Experiment 8)
- Textbooks listed in the References chapter of the report


