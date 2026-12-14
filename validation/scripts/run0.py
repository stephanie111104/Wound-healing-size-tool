import sys; sys.path.insert(0,'/home/claude/wound-healing-size-tool')
import numpy as np
from wound_tool import analysis as an, batch as bt
src, tag, mode = sys.argv[1], sys.argv[2], sys.argv[3]
g = bt.load_gray(src); a, s = bt.to_work(g)
if mode == 'old':
    an.drop_scratch_blobs = lambda C, XL, XR, **k: C
nl, nr, m = an.outline_0h(a)
np.savez('/home/claude/dbg/out_%s_%s.npz' % (tag, mode), nl=nl, nr=nr, a=a)
print(tag, mode, 'width median %.0f min %.0f' % (np.median(nr - nl), (nr - nl).min()))
