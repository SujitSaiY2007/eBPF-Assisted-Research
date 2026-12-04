# Paper figures

The script and output for every figure in the paper. The manuscript itself was submitted to the journal as a Word document and is not kept in this repository.

| File | Contents |
| --- | --- |
| `make_figures.py` | Draws Figs. 1 to 6 from `../experiments/raw/` and the frozen model, and Fig. 7 from the coding in Table V |
| `figures/` | Generated figures (PDF and PNG) |

```bash
python3 paper/make_figures.py   # needs numpy and matplotlib; run from any directory
```
