# 🔁 Repeated-profile stability

Original experiment: `run_repeat_stability.py`. This script uses the 1,680 recorded DuckDB phase-map observations to obtain paired raw/state ratios over 24 threshold/window geometries and performs a seeded bootstrap (20,000 samples by default). It does **not** execute fresh DuckDB queries.

From the **repository root**:

```bash
mkdir -p results
python experiments/repeat_stability/analysis/run_repeat_stability.py \
  --input experiments/repeat_stability/data/B_phase_map_profile_runs.csv \
  --csv results/B_repeat_stability.csv \
  --figure results/B_repeat_stability.pdf
```

Original code and original CSV data/output remain byte-for-byte unchanged. The existing CSV contains the original `profile_json` column, including references to files that are not present in the supplied archive. See the root [README](../../README.md) for requirements and scope.
