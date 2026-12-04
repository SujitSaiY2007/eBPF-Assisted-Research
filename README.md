# eBPF-Assisted Machine Learning for Cloud-Native Runtime Security

**Telemetry Overhead, In-Kernel Inference, and Containment Trade-offs**

Sujit Sai Y, Giri Nikhil Vaishnav, Shaik Mohammad Asif, and Ragavan K
School of Computer Science and Engineering, Vellore Institute of Technology, Vellore, India

This repository is the companion artifact for the paper above. It holds the eBPF probe, the user-space consumer and harness, the 350 run records behind every reported number, the processed tables, the script that draws the paper's figures, and the LaTeX sources of the manuscript.

> **Paper status:** submitted for journal review. The citation will be updated when the paper is published.
> All results in the paper come from commit [`d0870ab`](https://github.com/SujitSaiY2007/eBPF-Assisted-Research/tree/d0870ab5ff01040826bee779678aa974a5dfb604). Later commits reorganise files, documentation and script paths only; the run records, manifests, calibration data and processed tables are unchanged.

## What the study does

We built one pipeline (cgroup-scoped syscall tracing, ring-buffer transport, count features, a logistic-regression detector and containment through the cgroup v2 freezer) and measured each stage under a single protocol: five configurations, seven Docker workloads and ten repetitions, for 350 randomized runs.

| Result | Value |
| --- | --- |
| Telemetry cost per recorded event (amortized over the workload) | 12 to 15 µs (file, process), about 25 µs (connection) |
| Throughput loss | none measurable at 180 events/s; 54% to 57% at 48,000 events/s |
| Recorded events lost in transport | 0 of 8.87 million |
| In-kernel Q16.16 scoring | no overhead distinguishable from run-to-run variation; same run-level decision as user-space scoring on every run |
| In-kernel alert latency | median 11.4 µs after the triggering syscall (about 20 µs to user space) |
| User-space feature path | median 9.1 ms after the run |
| Detection | all 20 trained-anomaly runs flagged, no false positives; held-out connection burst missed in all 10 runs (overall recall 20 of 30) |
| cgroup freeze of an idle container | median 0.044 ms |

## Repository layout

```
.
├── paper/                     Manuscript sources (LaTeX) and figure script
│   ├── main.tex, sec_*.tex    Sections of the paper
│   ├── references.bib
│   ├── make_figures.py        Draws Figs. 1 to 7 (1 to 6 from experiments/raw)
│   ├── figures/               Generated figures (PDF and PNG)
│   └── build.sh               pdflatex + biber build
├── prototype/                 The system under test
│   ├── bpf/                   eBPF probe, in-kernel classifier, libbpf consumer, Makefile
│   ├── python/                Workloads, features, model, policy, recorder
│   ├── config/                Default pipeline configuration
│   ├── tests/                 Unit tests and live-kernel integration tests
│   └── preflight.sh           Host and toolchain check
├── experiments/               Data and analysis
│   ├── raw/                   The 350 final run records (one JSON file per run)
│   ├── manifests/             Run order, experiment matrix, host and toolchain manifest
│   ├── calibration/           Calibration windows and the frozen model
│   ├── processed/             Summary tables generated from raw/
│   ├── scripts/               Harness, calibration, processing and validation scripts
│   └── superseded/            Datasets from before each correction (not used for results)
└── literature/                Evidence base for the related-work comparison
    ├── evidence_extraction.md 40-study extraction (36 journal, 4 conference)
    └── quality_assessment.md  Qualitative quality assessment of the 40 studies
```

## Where each part of the paper lives

| Paper | Repository |
| --- | --- |
| Section IV, System Design | `prototype/bpf/`, `prototype/python/` |
| Section V-B, Workloads (Table II) | `prototype/python/workloads.py` |
| Section V-C and V-D, run procedure and matrix | `experiments/scripts/run_experiments.py`, `experiments/manifests/` |
| Section V-E, Calibration | `experiments/scripts/calibrate_model.py`, `experiments/calibration/` |
| Section V-G, Telemetry validation | `prototype/tests/`, `experiments/superseded/` |
| Section VI, Results and Figs. 1 to 6 | `experiments/raw/`, `experiments/processed/`, `paper/make_figures.py` |
| Section VI-B, overhead comparison between configurations | `experiments/scripts/overhead_equivalence.py` |
| Section VI-F, Table V and Fig. 7, comparison with existing work | `literature/evidence_extraction.md`, `paper/make_figures.py` |

## Reproducing the results

**Check the published data (any machine with Python 3.12):**

```bash
pip install numpy scikit-learn matplotlib scipy
python3 experiments/scripts/validate_matrix.py     # checks all 350 records
python3 experiments/scripts/process_results.py     # regenerates experiments/processed/
python3 paper/make_figures.py                       # regenerates paper/figures/
python3 experiments/scripts/overhead_equivalence.py experiments/raw   # Section VI-B ratios (needs scipy)
bash prototype/tests/run_unit_tests.sh              # unit tests (live-kernel tests skip without root)
```

`process_results.py` reproduces the committed tables in `experiments/processed/` byte for byte.

**Rerun the experiment (Linux with root, Docker and an eBPF toolchain):**

```bash
bash prototype/preflight.sh                          # check kernel, clang, libbpf, bpftool, Docker
make -C prototype/bpf                                # build probe and consumer
sudo bash prototype/tests/run_integration_tests.sh   # live-kernel tests
sudo python3 experiments/scripts/calibrate_model.py  # train and freeze the model (seed 999)
sudo python3 experiments/scripts/run_experiments.py  # 350 runs in randomized order (seed 2026)
```

The original testbed was Ubuntu 24.04.3 LTS under WSL2 (kernel 6.6.87.2), Clang 18.1.3, libbpf 1.3.0, Docker 29.1.3, Python 3.12.3 and scikit-learn 1.4.1. The full manifest is in `experiments/manifests/env_manifest.json`.

## Superseded datasets

Two silent defects in earlier versions produced plausible but invalid results (paper, Section V-G). The datasets from before each correction are kept in `experiments/superseded/` so that the effect of each fix can be inspected. See [`experiments/superseded/README.md`](experiments/superseded/README.md).

## Citation

See [`CITATION.cff`](CITATION.cff). Until the paper is published, please cite it as:

> Sujit Sai Y, Giri Nikhil Vaishnav, Shaik Mohammad Asif, and Ragavan K, "eBPF-Assisted Machine Learning for Cloud-Native Runtime Security: Telemetry Overhead, In-Kernel Inference, and Containment Trade-offs," manuscript under review, 2026.

## License

Released under the [Apache License 2.0](LICENSE).

## Contact

Corresponding author: Ragavan K, ragavan.k@vit.ac.in
