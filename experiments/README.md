# Experiments

Data and analysis for the paper. Every reported number comes from `raw/`.

| Directory | Contents |
| --- | --- |
| `raw/` | The 350 final run records, one JSON file per run, named `run_<config>_<workload>_rep<0-9>.json` |
| `manifests/` | `run_order.json` (randomized execution order, seed 2026), `experiment_matrix_manifest.json` (5 configurations × 7 workloads × 10 repetitions), `env_manifest.json` (host and toolchain) |
| `calibration/` | `calibration_dataset.json` (16 training windows, seed 999) and `lr_model_frozen.json` (frozen model with its Q16.16 parameters) |
| `processed/` | Summary tables and metrics generated from `raw/` by `scripts/process_results.py` |
| `scripts/` | Harness and analysis scripts (see below) |
| `superseded/` | Datasets from before each correction, kept for inspection only. See [`superseded/README.md`](superseded/README.md) |

## Configurations and workloads

| Configuration | Active stages |
| --- | --- |
| A | Baseline, no instrumentation |
| B | eBPF probe and ring-buffer consumer |
| C | B + user-space floating-point classifier |
| D | B + in-kernel Q16.16 fixed-point classifier |
| E | C + cgroup v2 freeze and thaw |

| Workload | Class | Behaviour |
| --- | --- | --- |
| B1 | Benign | Idle |
| B2 | Benign | File processing |
| B3 | Benign | Process churn |
| B4 | Benign | Local client and server |
| A1 | Anomalous | Drop and execute |
| A2 | Anomalous | File sweep |
| A3 | Anomalous, held out of training | Connection burst |

## Scripts

| Script | Purpose |
| --- | --- |
| `run_experiments.py` | Runs the 350-run matrix in randomized order and writes `raw/` (needs root and Docker) |
| `calibrate_model.py` | Collects calibration windows, trains and freezes the model (needs root and Docker) |
| `process_results.py` | Builds the tables in `processed/` from `raw/` |
| `validate_matrix.py` | Checks all 350 records for completeness, schema and consistency |
| `compute_stats.py`, `statistical_analysis.py`, `analyze_run_results.py` | Descriptive statistics over `raw/` |
| `measure_features.py` | Reports the mean per-window syscall counts of each workload |
| `overhead_equivalence.py` | Throughput ratios of C, D and E against B with 95% Welch intervals on the log scale and the pooled estimate (paper Section VI-B, Supplementary Table S6a). Usage: `python3 experiments/scripts/overhead_equivalence.py experiments/raw out.json`; needs SciPy |

Run the scripts from the repository root, for example `python3 experiments/scripts/validate_matrix.py`. The paper's figures are drawn by [`../paper/make_figures.py`](../paper/make_figures.py).

## Provenance notes

- `manifests/env_manifest.json` was written on 13 October 2026, when the testbed was set up; the final run records in `raw/` are dated 22 October 2026 and were produced on the same host and toolchain. The workload image was referenced by tag (`python:3.12-slim`); its digest was not recorded.
- `run_experiments.py` now fails an instrumented run when the consumer's final stats record is missing. This check was added after the experiment (December 2026). The harness that produced the released records fell back to counting the parsed events and to zero reservation failures in that case, and the records cannot show whether the fallback was ever used. `--allow-missing-stats` restores the original behaviour.

