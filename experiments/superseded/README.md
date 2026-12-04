# Superseded datasets

These datasets were produced before each correction described in Section V-G of the paper. They are kept so that the effect of each change can be inspected. **No reported result uses them.** All results come from [`../raw/`](../raw/).

| Dataset | Calibration | Runs | Why it was superseded |
| --- | --- | --- | --- |
| `raw_v1_early_exit_loader/` | `calibration_v1_early_exit_loader/` | 350 | The consumer loop ended early under load and captured only part of the events, while the loss counters still showed zero loss |
| `raw_v2_same_code_anomalies/` | `calibration_v2_same_code_anomalies/` | 350 | The anomalous workloads were indistinguishable from benign ones in the syscall types that the probe records |
| `raw_v3_python_configD/` | `calibration_v3_python_configD/` | 350 | Earlier dataset in which configuration D scored in user space; kept for audit |

The integration tests in [`../../prototype/tests/`](../../prototype/tests/) now catch both defects.
