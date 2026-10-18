# 🔄 Lifecycle maintenance-jitter recombination

Original experiment scripts: `run_lifecycle_jitter.py` and `make_lifecycle_figure.py`. They combine **24 recorded fused-query cases** with **20 recorded maintenance ticks** under reuse values `{1, 2, 3, 4, 8}` to give **2,400 deterministic epoch comparisons**. They do **not** benchmark 2,400 new database queries.

From the **repository root**:

```bash
python experiments/lifecycle_analysis/analysis/run_lifecycle_jitter.py
python experiments/lifecycle_analysis/analysis/make_lifecycle_figure.py
```

Inputs: `data/B_selector_sweep.csv`, `data/B_state_maintenance.csv` relative to this experiment directory. Outputs are written beside the original scripts in `analysis/`. The plotted PDF is generated locally and Git-ignored; no pre-rendered figures are included. Original script and CSV bytes remain unchanged. See the root [README](../../README.md).
