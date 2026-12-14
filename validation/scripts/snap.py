import sys; sys.path.insert(0,'/home/claude/wound-healing-size-tool')
import numpy as np
from scipy import ndimage as ndi
from scipy.ndimage import median_filter
from skimage.morphology import remove_small_objects
from wound_tool import analysis as an

def snap(a0, nl, nr, s=2.0, k=0.25, reach=60, inward=40, sheet=150, med=9):
    H, W = a0.shape
    t = ndi.gaussian_filter(an.band_texture(a0), s)
    xx = np.arange(W)[None, :]
    core = (xx > nl[:, None] + 60) & (xx < nr[:, None] - 60)
    out = (xx < nl[:, None] - sheet) | (xx > nr[:, None] + sheet)
    E, C = np.median(t[core]), np.median(t[out])
    cell = t > E + k * (C - E)
    lab, n = ndi.label(cell)
    keep = np.unique(lab[out & cell]); keep = keep[keep > 0]
    cell = np.isin(lab, keep)                       # only texture connected to the sheet
    mid = ((nl + nr) / 2).astype(int)
    L = np.empty(H); R = np.empty(H)
    for r in range(H):
        lo = int(max(0, nl[r] - reach)); hi = int(min(W, nr[r] + reach))
        row = cell[r]
        lim = int(min(mid[r], nl[r] + inward)); c = np.where(row[lo:lim])[0]; L[r] = lo + c[-1] + 1 if c.size else nl[r]
        lim = int(max(mid[r], nr[r] - inward)); c = np.where(row[lim:hi])[0]; R[r] = lim + c[0] - 1 if c.size else nr[r]
    L = median_filter(L, med, mode='nearest'); R = median_filter(R, med, mode='nearest')
    return L, R, cell, (E, C)
