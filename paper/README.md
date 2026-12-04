# Paper sources

LaTeX sources of the manuscript (IEEEtran journal class, biblatex with biber).

| File | Contents |
| --- | --- |
| `main.tex` | Title, authors, abstract and section order |
| `sec_intro.tex` … `sec_threats.tex` | One file per section; `sec_threats.tex` also holds the Data Availability statement |
| `references.bib` | Bibliography |
| `make_figures.py` | Draws Figs. 1 to 6 from `../experiments/raw/` and the frozen model, and Fig. 7 from the coding in Table V |
| `figures/` | Generated figures (PDF for LaTeX, PNG for preview) |
| `build.sh` | Builds `main.pdf` |

```bash
python3 paper/make_figures.py   # needs numpy and matplotlib
sh paper/build.sh               # needs pdflatex and biber
```
