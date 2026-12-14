import sys; sys.path.insert(0,'/home/claude/wound-healing-size-tool')
import numpy as np
from scipy import ndimage as ndi
from PIL import Image
from wound_tool import analysis as an, batch as bt
R='/home/claude/u/reg/'
wells={'B4':('261020_D_gb.20_B4_%s.jpg',['6H','24H']),'C4':('261020_D_gb.20_C4_%s.jpg',['6H','24H']),'E2':('20261028_DFB_%s_E2_ch00_SV.jpg',['6H','24H'])}
for w,(pat,ts) in wells.items():
    o=np.load('/home/claude/dbg/out_%s_new.npz'%w); a0=o['a']
    XL,XR=an.snap_to_cells(a0,o['nl'],o['nr']); band0=an.outline_mask(XL,XR,a0.shape); deb0=an.debris_map_0h(a0,band0)
    for t in ts:
        at,_=bt.to_work(bt.load_gray(R+pat%t))
        (dy,dx),n,_,_=an.align(a0,at,edges=(XL,XR))
        if n<2: dy,dx=0,0
        band=an.outline_mask(XL,XR,at.shape,dy,dx); op=an.gap_mask(at,a0,band,dy,dx)
        debt=an.shift_img(deb0.astype(float),dy,dx,fill=0)>0.5
        op=an.drop_round_debris(op,band,debt,at.shape[1],at=at)
        old=an.drop_floating_cells(op,band,at.shape[1]); new=an.drop_floating_cells(an.drop_speck_halos(op,band,at),band,at.shape[1])
        A0=band0.sum()
        print(w,t,'closure old %.1f%% new %.1f%%'%(100*(1-old.sum()/A0),100*(1-new.sum()/A0)),flush=True)
        g=np.clip(at,0,255).astype(np.uint8)
        def ov(m):
            rgb=np.stack([g]*3,-1).astype(float); rgb[m]=0.5*rgb[m]+0.5*np.array([60,150,220])
            ed=band^ndi.binary_erosion(band,iterations=2); rgb[ed]=[255,0,0]; return rgb.astype(np.uint8)
        x0=max(0,int(np.where(band.any(0))[0].min())-100); x1=int(np.where(band.any(0))[0].max())+100
        im=np.concatenate([ov(old)[:,x0:x1],np.full((at.shape[0],20,3),255,np.uint8),ov(new)[:,x0:x1]],1)
        Image.fromarray(im).resize((im.shape[1]//2,im.shape[0]//2)).save('/home/claude/dbg/reg_%s_%s.png'%(w,t))
