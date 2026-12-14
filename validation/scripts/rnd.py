import numpy as np
from scipy import ndimage as ndi
from skimage.measure import label, regionprops
from skimage.morphology import disk

def drop_round_objects(op, band, W, r=6, min_round=0.6, min_solid=0.9, max_area=None, tiny=None, edge=6):
    """Round blobs (rounded/floating cells, beads) and tiny specks in the gap -> counted as open."""
    s = W / 2576
    max_area = max_area or 3500 * s * s
    tiny = tiny or 400 * s * s
    cells = band & ~op
    out = op.copy()
    border = ~ndi.binary_erosion(band, iterations=edge, border_value=1)
    lab = label(cells)
    for rp in regionprops(lab):                      # tiny pieces not touching the sheet side
        if rp.area < tiny:
            sl = lab[rp.slice] == rp.label
            if not border[rp.slice][sl].any():
                out[rp.slice][sl] = True
    cells = band & ~out
    core = ndi.binary_opening(cells, structure=disk(r))   # cut thin bridges and cell processes
    lab = label(core)
    for rp in regionprops(lab):
        if rp.area > max_area:
            continue
        sl = lab[rp.slice] == rp.label
        fp = regionprops(ndi.binary_fill_holes(sl).astype(int))[0]
        if fp.axis_minor_length / max(fp.axis_major_length, 1) >= min_round and fp.solidity >= min_solid:
            m = np.zeros_like(cells); m[rp.slice] = sl
            m = ndi.binary_dilation(m, structure=disk(r + 2)) & cells
            out |= m
    return out
