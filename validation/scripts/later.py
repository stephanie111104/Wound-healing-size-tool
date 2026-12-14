import sys; sys.path.insert(0,'/home/claude/wound-healing-size-tool')
import numpy as np
from wound_tool import analysis as an, batch as bt
D='/home/claude/u/run/'
o=np.load('/home/claude/dbg/out_B2_new.npz'); a0=o['a']
XL,XR=an.snap_to_cells(a0,o['nl'],o['nr'])
band0=an.outline_mask(XL,XR,a0.shape); deb0=an.debris_map_0h(a0,band0)
for t in ['6H','24H']:
    g0=bt.load_gray(D+'261117_D_si_B2_0H.jpg'); gt=bt.load_gray(D+'261117_D_si_B2_%s.jpg'%t)
    if gt.shape!=g0.shape:
        from PIL import Image
        gt=np.asarray(Image.fromarray(gt.astype(np.float32),mode='F').resize((g0.shape[1],g0.shape[0]),Image.LANCZOS)).astype(float)
    at,_=bt.to_work(gt)
    (dy,dx),n,best,spread=an.align(a0,at,edges=(XL,XR))
    if n<2: dy,dx=0,0
    band=an.outline_mask(XL,XR,at.shape,dy,dx)
    op=an.gap_mask(at,a0,band,dy,dx)
    debt=an.shift_img(deb0.astype(float),dy,dx,fill=0)>0.5
    op1=an.drop_round_debris(op,band,debt,at.shape[1],at=at)
    np.savez_compressed('/home/claude/dbg/later_%s.npz'%t,at=at,band=band,op=op,op1=op1,shift=(dy,dx))
    print(t,'shift',dy,dx,n)
