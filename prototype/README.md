# Prototype

The system under test: a cgroup-scoped eBPF syscall probe, a libbpf ring-buffer consumer, count features, a logistic-regression detector (in user space or in the probe) and a staged response that can freeze the container's cgroup.

```
container workload → eBPF tracepoints (execve, openat, connect, unlink, unlinkat)
  → cgroup filter → ring buffer → consumer (JSON lines)
  → 1 s windows of 5 counts → logistic regression (float in user space, or Q16.16 in the probe)
  → OBSERVE / DETECT-LOG / CONTROLLED-MITIGATION (cgroup freeze) / ROLLBACK
```

| Path | Contents |
| --- | --- |
| `bpf/telemetry.bpf.c` | Kernel probe: cgroup filter, counters, ring-buffer records, optional in-kernel classifier |
| `bpf/kernel_lr_feasibility.bpf.c` | Stand-alone Q16.16 classifier used by the feasibility test |
| `bpf/telemetry_loader.c` | libbpf consumer: loads, arms and drains the probe, writes JSON lines |
| `bpf/Makefile` | Builds the probe objects and the consumer with Clang |
| `python/workloads.py` | The seven workloads (B1 to B4, A1 to A3) |
| `python/features.py` | Per-window count features |
| `python/model.py` | Logistic regression training and scoring |
| `python/policy.py` | Staged response state machine (the cgroup freeze and thaw are driven by `experiments/scripts/run_experiments.py`) |
| `python/recorder.py` | Reproducibility manifest writer |
| `config/default.json` | Default pipeline configuration |
| `tests/` | Unit tests (`run_unit_tests.sh`) and live-kernel integration tests (`run_integration_tests.sh`, needs root) |
| `preflight.sh` | Checks the kernel, toolchain and Docker |

## Requirements

Linux x86-64 with cgroup v2, BTF and tracefs; Clang/LLVM with the BPF target, libbpf, bpftool, Docker, Python 3.12 and the packages in `requirements.txt`. The probe, consumer and harness run as root.

## Build and test

```bash
bash prototype/preflight.sh
make -C prototype/bpf
bash prototype/tests/run_unit_tests.sh                # no root needed; live-kernel tests are skipped
sudo bash prototype/tests/run_integration_tests.sh    # builds the probe and runs every test against the live kernel
```

The live-kernel tests (Section V-G of the paper) check the cgroup filter, that the in-kernel classifier alerts exactly when its logit reaches zero, and that the consumer stays alive under event load. The Q16.16 export of the model is done in `experiments/scripts/calibrate_model.py`. The experiment harness that drives this prototype is in [`../experiments/scripts/`](../experiments/scripts/).
