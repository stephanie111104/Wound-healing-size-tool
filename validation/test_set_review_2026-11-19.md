# Wound tool: test-set review (2026-11-19, updated 2026-12-02)

> Record of the November 2026 test run, kept as written. Later changes: the manual 0 h outline override was removed (f8d8c40); speck handling at 0 h and at later time points was reworked in December (8357753, 09a53f1, 99865e4). The per-well outputs of this run were not kept; it can be re-run from the lab's copy of the test set.

Code tested: `edits-tool` at commit 3cb9fdb (the method commits after it add only the manual override and a QC message). Alignment was then rebuilt in 781f61a (see Shipped).

## Test set
- Source: OneDrive download, 21 folders = 17 unique experiments (~680 wells, ~2,100 images). The renamed folders 261015, 261020, 261028 and 261103 duplicate raw folders.
- Sample run: 94 wells (about 6 per experiment, half DFB and half GFB) plus the known problem wells B4, C4, D5 and E2. 300 images; all ran without errors.

## Findings
1. **0 h outline is good in about 80-85% of wells** by eye. 261029, 261103 and the 2026.11.17 gi plate are clean.
2. **0 h outline too narrow where tiny sharp specks sit in the empty scratch.** Speck texture is read as cells, and the edge stops short.
   Examples: 16C GFB-B4 (misses about a third of the scratch), 16C GFB-E4, 09.03 GFB-B4 (bottom right), si DFB-D2 (top right).
3. **Spiky or jagged edges** in a few wells: gi DFB-D3, si DFB-D2, 09.03 DFB-D3. These cause small area errors.
4. **Ambiguous debris strips next to the scratch** (parallel bands with blurry spots). The tool sometimes includes them and sometimes doesn't. Needs a lab decision: is that strip part of the scratch?
5. **Round floating objects counted as cells at later time points.** Most visible in 2026.11.17 16C at 6 h (GFB wells at 43-49% closure after 6 h) and 16C DFB-B6 at 24 h. This inflates closure.
6. **Alignment between time points** (fixed in 781f61a; see Shipped).
   - Before: confirmed failure on 261029 GFB-B6 at 6 h (tool shifted 71 px, the scratch actually moved about 140 px). Clean wells with little fixed debris were at risk.
   - The blurry band in the images is the lab's alignment marker (drawn on the plate to line up photos), so it is the best fixed landmark.
   - Stage shifts between time points are large: median 76 px, 90th percentile 177 px (in confident images).
7. **20261111: low closure (1-7% at 24 h) looks real**, not a detection failure. Cells barely entered the gap. The 24 h images are much darker (mean 71 vs 142 at 0 h), and the tool handles that.
8. **Closure decreased between time points** in 16C GFB-B4, 20261112 DFB-C6 and 20261105 GFB-C4, all linked to findings 2, 5 or 6.

## Shipped
- Manual 0 h outline override: put a corrected outline at `corrections/<Well>_0h.roi` in the plate folder (later removed).
- README: macOS "Open Anyway" instructions.
- **Alignment rebuilt (781f61a):**
  - Matches marker ink and debris (fixed to the plate) at the 16 strongest spots. It skips the burned-in scale bar (fixed to the camera) and the strips around the moving cell fronts, then takes a consensus within 10 px.
  - Results on 94 wells / 206 later images:
    - Wells whose time points don't chain consistently (>10 px): 19 → 5.
    - Images with 0-1 confident matches: 24 → 14.
    - Agreement with an independent profile check is unchanged (68/71).
    - 261029 GFB-B6 is fixed (−140 px at 6 h).
  - If fewer than 2 spots match, the outline is left unshifted and QC flags it ("Could not line up with 0h…").
  - Manual fix per time point: move the exported `outlines/<Well>_<t>h_outline.roi` into place in Fiji and save it as `corrections/<Well>_<t>h.roi`.
  - Notes give each shift in original-image pixels and say what it was aligned on.

## Proposed next fixes (as of 2026-12-02)
1. Round floating objects: reject small, round, high-contrast blobs at later time points unless they are elongated or connected to the cell sheet.
2. Speck-proof edge tracing at 0 h: specks are tiny and isolated, cells are long, so require elongated or connected structure before an edge stops.
3. Spiky edges (finding 3).
4. Validation: hand-measure 5-8 wells in Fiji to put an error number on the tool.
