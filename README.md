# ⏱️ ThreshMoment

**Residual-Aware Route Comparison for Exact Historical Range Aggregation**

ThreshMoment investigates how to select exact execution routes for historical range aggregation when a query may overlap only part of the materialized time grid. Every eligible route must return the same answer as raw SQL; the choice is therefore about **query work, maintained-state footprint, and update cost**, rather than approximation quality.

> **Repository scope.** This repository keeps the original Python analysis code and the CSV/JSON records available in the supplied source archive. It is **not** the full DuckDB native fused-operator implementation or the complete 132-width census benchmark. Recorded experiments can be **reanalyzed**, but the source archive does not contain the code needed to rerun every database experiment reported in the paper.

## ✨ Main contributions

- **🧩 Exact residual-aware decomposition.** A half-open historical query is partitioned into raw left/right boundary fragments and fully covered grid cells. The complete cells are served from maintained composable statistics, while partial cells retain raw-SQL semantics.
- **⚖️ Shared work-based route comparison.** Raw execution and candidate maintained grids are compared using boundary rows **b**, interior state cells **c**, state footprint **f**, and maintenance work **u**. Semantic feasibility and calibration-independent dominance are checked before lifecycle costing; raw SQL remains an admissible fallback.
- **📐 Lifecycle and candidate-coverage analysis.** The paper evaluates the tradeoff among grid widths, recurring read savings, and update overhead. It also distinguishes an omitted optimal width (coverage error) from misranking among available widths (selection error): a geometry-only rule retains 27 candidates from a 132-width census.

The paper reports a native fused state–boundary route in DuckDB 1.5.5, with 5.29–10.42× speedup over raw SQL across 24 query geometries. Those native implementation sources are **not included** in this archive; the scripts below reproduce analyses of **recorded measurements**, not the native benchmark execution.

## 🗂️ Repository structure

```text
ThreshMoment/
├── 📘 README.md
├── 📦 requirements.txt
├── 🧰 requirements-figures.txt         # Optional legacy figure-tool dependencies
├── 🚫 .gitignore
├── 📜 LICENSE_NOTICE.md
├── 🧾 PROVENANCE.json
│
├── 📂 data/                            # Original supplementary records
│   ├── B03_native_geometry.json
│   ├── B06_ratio_of_medians.csv
│   └── B_phase_map_profile_runs.csv
│
├── 📂 experiments/
│   ├── 📂 repeat_stability/             # 24-cell paired-profile bootstrap
│   │   ├── 📖 README.md
│   │   ├── 📂 analysis/
│   │   │   ├── 🐍 run_repeat_stability.py
│   │   │   └── 📊 B_repeat_stability.csv
│   │   └── 📂 data/
│   │       └── 📊 B_phase_map_profile_runs.csv
│   │
│   └── 📂 lifecycle_analysis/           # Reuse/update cost recombination
│       ├── 📖 README.md
│       ├── 📂 analysis/
│       │   ├── 🐍 run_lifecycle_jitter.py
│       │   ├── 🐍 make_lifecycle_figure.py
│       │   ├── 📊 B_lifecycle_jitter.csv
│       │   └── 📊 B_lifecycle_jitter_summary.csv
│       └── 📂 data/
│           ├── 📊 B_selector_sweep.csv
│           └── 📊 B_state_maintenance.csv
│
└── 📂 scripts/
    └── 📂 figure_utilities/           # Original archival manuscript utilities
        ├── 🐍 outline_figure_fonts.py
        ├── 🐍 r74p38_fig_audit.py
        ├── 🐍 redraw_targets.py
        └── 🐍 verify_build.py
```

**Preservation policy:** The **7 original `.py` files are unchanged**, as are all **8 original CSV files** (including the original duplicate profile file), and the JSON data file. The script and data **base filenames are unchanged**; only version-stamped folders were replaced with descriptive directory names. No paper PDF, LaTeX source, bibliography, or pre-rendered experimental figure is shipped.

## ⚙️ Setup

Use Python **3.10+** and install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate       # On Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

The retained analysis scripts work on the provided CSV inputs; they do not need the original telemetry dataset or a running DuckDB instance for **CSV-based replay**.

## 🚀 Running the experiments

Run these commands from the repository root unless indicated otherwise.

### 1. 🔁 Repeated-profile stability analysis

The original script forms paired raw/state observations from the 1,680 recorded route-profile rows and computes a per-geometry bootstrap analysis (24 threshold/window combinations, default 20,000 resamples with seed `20260928`).

```bash
mkdir -p results
python experiments/repeat_stability/analysis/run_repeat_stability.py \
  --input experiments/repeat_stability/data/B_phase_map_profile_runs.csv \
  --csv results/B_repeat_stability.csv \
  --figure results/B_repeat_stability.pdf \
  --bootstrap 20000 --seed 20260928
```

- **Input:** `experiments/repeat_stability/data/B_phase_map_profile_runs.csv` (1,680 rows).
- **Outputs:** a 24-row statistics CSV and a locally generated PDF visualization. `results/` is Git-ignored, so these outputs will not be committed accidentally.
- **Reference output:** `experiments/repeat_stability/analysis/B_repeat_stability.csv` (original CSV, unmodified).

### 2. 🔄 Lifecycle maintenance-jitter analysis

The original script combines 24 previously recorded fused-query cases with 20 measured maintenance ticks at five query-reuse settings, producing **2,400 scenarios**. This is a **deterministic recombination of measured costs**, not 2,400 new database executions.

```bash
python experiments/lifecycle_analysis/analysis/run_lifecycle_jitter.py
```

- **Inputs:** `experiments/lifecycle_analysis/data/B_selector_sweep.csv` (24 rows) and `B_state_maintenance.csv` (20 rows).
- **Outputs:** `experiments/lifecycle_analysis/analysis/B_lifecycle_jitter.csv` (2,400 rows) and `B_lifecycle_jitter_summary.csv` (5 rows).
- **Important:** the original script writes to its own `analysis/` directory and overwrites the bundled reference CSV files. Copy those files first if you want to preserve their timestamps.

**Optional original plotting script:**

```bash
python experiments/lifecycle_analysis/analysis/make_lifecycle_figure.py
```

This generates `B_r72_lifecycle_jitter.pdf` locally in the `analysis/` directory. It is **not distributed in this repository** and `.gitignore` prevents tracking generated PDFs.

### 3. 📋 Inspect recorded phase-map evidence

The root `data/` directory contains the original measured profile table, ratio-of-medians table, and a separate saved geometry descriptor. No replacement data were synthesized or altered during packaging. The `profile_json` column in both copies of the profile CSV is preserved **exactly**, even though some paths it mentions may point to profiling artifacts absent from this archive.

## 🧪 Reproducibility and limitations

| Component | Included? | Evidence type |
|---|---|---|
| Paired DuckDB profile stability | ✅ Script, measured input, recorded output | Bootstrap of existing measurements |
| Maintenance/reuse lifecycle analysis | ✅ Scripts, recorded inputs and outputs | Recombination of existing measurements |
| Historical phase-map records | ✅ CSV files | Stored profiling observations |
| Full DuckDB native fused operator | ❌ Not in original ZIP | Requires original native source |
| 132-width candidate census runner | ❌ Not in original ZIP | Requires original benchmark source |
| Full system/end-to-end reproduction | ❌ Not claimed | Beyond the supplied archive |

### 🗃️ Archival figure utilities

The four scripts in `scripts/figure_utilities/` are retained **byte-for-byte** from the original source archive so that none of the original Python code is silently removed. They reference now-excluded manuscript PDFs, assets from adjacent projects, or external absolute paths. They are **not** entry points for the two runnable analyses above and **are not expected to run end-to-end from this GitHub archive**. Their original optional dependencies are listed in `requirements-figures.txt`.

## 🔀 Directory renaming map

| Original folder | GitHub folder |
|---|---|
| `evidence/historical_r80/r71_experiment_expansion/B/` | `experiments/repeat_stability/analysis/` |
| `evidence/historical_r80/r71_experiment_expansion/data/` | `experiments/repeat_stability/data/` |
| `evidence/historical_r80/r72_experiment_expansion/B/` | `experiments/lifecycle_analysis/analysis/` |
| `evidence/historical_r80/r72_experiment_expansion/data/` | `experiments/lifecycle_analysis/data/` |
| `scripts/archived_paper_figures/` | `scripts/figure_utilities/` |

All original experimental **script filenames**, existing input CSV filenames, and output CSV filenames remain unchanged; original `../data` paths and script-relative paths therefore continue to work when invoked as documented.

## 📄 Data and license notice

See [`LICENSE_NOTICE.md`](LICENSE_NOTICE.md) and [`PROVENANCE.json`](PROVENANCE.json). The supplied archive does not grant a new software/data redistribution license; verify upstream permissions and any double-blind review requirements **before** making a public GitHub repository.
