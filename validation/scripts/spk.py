import sys; sys.path.insert(0,'/home/claude/wound-healing-size-tool')
import numpy as np
from scipy import ndimage as ndi
from skimage.measure import label, regionprops
from skimage.morphology import disk
from wound_tool import analysis as an

def drop_speck_halos(op, band, at, q=97, min_piece=500, min_thin=100, thin_elong=3.0,
                     cut=4, max_area=4000, min_frac=0.05, min_open=20000, min_round=0.75, max_round=3000):
    s = at.shape[1] / 2576
    ref = band & ndi.binary_erosion(op, iterations=max(1, int(round(30 * s))))   # clearly empty plastic
    if ref.sum() < min_open * s * s:
        return op
    bt = ndi.gaussian_filter(an.band_texture(at), 1.0)
    det = label(bt > np.percentile(bt[ref], q))
    keep = np.zeros(det.max() + 1, bool)
    for r in regionprops(det):
        if r.area >= min_piece * s * s or (r.area >= min_thin * s * s and
                                           r.axis_major_length / max(r.axis_minor_length, 1) >= thin_elong):
            keep[r.label] = True
    real = keep[det]                                                  # cell outlines, not specks
    cells = band & ~op
    se = disk(max(1, int(round(cut * s))))
    core = ndi.binary_opening(cells, structure=se)                   # cut thin necks: speck halo stuck to a cell
    lab = label(core)
    out = op.copy()
    for r in regionprops(lab):
        if r.area > max_area * s * s:
            continue
        sl = lab[r.slice] == r.label
        fp = regionprops(ndi.binary_fill_holes(sl).astype(int))[0]
        round_ = fp.axis_minor_length / max(fp.axis_major_length, 1) >= min_round and fp.solidity >= 0.9
        if real[r.slice][sl].mean() < min_frac or (round_ and fp.area <= max_round * s * s):
            m = np.zeros_like(cells); m[r.slice] = sl
            out |= ndi.binary_dilation(m, structure=se, iterations=2) & cells
    rest = label(band & ~out)                                         # crumbs left over, away from the sheet
    border = ~ndi.binary_erosion(band, iterations=6, border_value=1)
    for r in regionprops(rest):
        if r.area < 400 * s * s:
            sl = rest[r.slice] == r.label
            if not border[r.slice][sl].any() and real[r.slice][sl].mean() < min_frac:
                out[r.slice][sl] = True
    return out
