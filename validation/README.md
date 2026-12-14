# Validation material

Everything used to test and debug the tool is kept here, including unsuccessful cases, until the manuscript is final. Representative examples and limitations will be chosen from it later.

| Folder | Contents |
| --- | --- |
| `inputs/` | Raw images of the wells used for regression checks: 261020 gb.20 B4 and C4 (0/6/24 h), 20261028 DFB E2 (0/6/24 h), 261028 gi.1 D5 (0 h). The 261117 si B2 well is in `examples/`. |
| `reported_failures/` | Overlays from older versions of the tool showing errors reported by the lab (C4 24 h undercount, B4 split outline, D5 cells read as scratch, B2 0 h bumps into the scratch, B2 6 h specks counted as cells). |
| `checks_2026-12/` | Images made while fixing the December 2026 problems. `*_before_after.jpg`: final before/after for B2. `cmp_*`: 0 h outline before (red) and after (green) the speck-ghost fix. `snapfull_*`: 0 h outline before (red) and after (green) snapping to the cell edges. `reg_*`, `spk_*`: later time points before (left) and after (right) the speck fix. `d24`: an unsuccessful per-pixel version of the speck fix that opened flat cells at 24 h (rejected). `rnd_*`, `doh`: unsuccessful shape-only and blob-detector attempts. Others are zoomed debugging crops. |
| `scripts/` | Development scripts used for these checks (paths are hard-coded to the development machine). `snap.py`, `spk.py`, `rnd.py` are prototypes of functions now in `src/wound_tool/analysis.py`. |
| `test_set_review_2026-11-19.md` | Results of the 94-well, 17-experiment test run (November 2026) and the alignment evaluation. |

The full test set (about 2,100 images from 17 experiments) is too large for this repository and stays in the lab's storage.
