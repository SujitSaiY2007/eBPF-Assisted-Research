# Contributing

Thanks for taking an interest in this research artifact.

## Before making changes

- Read the project overview and reproduction steps in [README.md](README.md).
- Keep changes focused and explain the research or maintenance reason for them.
- Do not edit the published run records, manifests, calibration data, or processed result tables merely to make them look cleaner. The paper's reported results are tied to commit `d0870ab`.
- If a change affects experiment behavior, document the effect and keep the reproduction procedure consistent.

## Validation

For documentation-only changes, review the Markdown rendering and verify that referenced paths exist.

For changes affecting the published data or analysis pipeline, run the relevant checks from the repository root:

```bash
python3 experiments/scripts/validate_matrix.py
python3 experiments/scripts/process_results.py
python3 paper/make_figures.py
bash prototype/tests/run_unit_tests.sh
```

For changes to the live eBPF prototype, also consult the Linux, root, Docker, and eBPF toolchain requirements in [README.md](README.md), then run the applicable integration tests.

## Pull requests

Please include:

- A concise description of what changed and why.
- The files or components affected.
- The validation commands you ran and their outcomes.
- Any impact on reproducibility, reported results, or the documented environment.

Avoid claiming that experiments were rerun unless they were actually executed.
