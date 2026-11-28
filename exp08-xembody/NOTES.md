# Experiment 8 — notes

Base project: `AISR-Cross-Embodiment-PyBullet-main` (course zip; not copied here).

## Files here
- `exp08.ipynb` — kinematic surrogate of the four arms (DLS IK), scripted expert, joint-space vs
  task-space transfer, behaviour cloning (BC-agnostic vs BC-proprio with scikit-learn MLPRegressor)
  and the plot of the PyBullet CSV results. Outputs are from the original run.
- `results/` — PyBullet result CSVs and figures from `experiments/01..05_*.py`.
- `figs/` — figures produced by `exp08.ipynb`.

## Commands (from the base project folder)
```bash
conda env create -f environment.yml && conda activate aisr-xembody
python experiments/00_check_setup.py          # expect: SETUP OK
python experiments/01_explore_embodiments.py
python experiments/02_joint_space_transfer.py
python experiments/03_task_space_transfer.py
python experiments/04_learn_once_deploy_many.py
python experiments/05_multi_embodiment.py
```
