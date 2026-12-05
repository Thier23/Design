from PIL import Image, ImageFilter; import numpy as np
src=Image.open('/root/.claude/uploads/7b4fe2c7-b471-5ad3-a35d-1620941e28da/3fbba717-image.jpg').convert('RGB')
K=3; W,H=src.size
big=np.array(src.resize((W*K,H*K),Image.LANCZOS)).astype(float)/255
COL={'blue':np.array([18,49,148])/255,'cyan':np.array([74,161,206])/255,'grey':np.array([77,77,77])/255}
r,g,b=big[...,0],big[...,1],big[...,2]
# alpha per layer via projection on white->colour line
def alpha_for(c):
    d=1-c; a=((1-big)@d)/(d@d)
    proj=1-a[...,None]*d; err=np.abs(big-proj).sum(-1)
    return np.clip(a,0,1),err
layers={}
errs={k:alpha_for(c) for k,c in COL.items()}
best=np.argmin(np.stack([errs[k][1] for k in COL]),0)
names=list(COL)
for i,k in enumerate(names):
    a,_=errs[k]; a=np.where(best==i,a,0)
    a=np.clip((a-0.5)*1.6+0.5,0,1)  # tighten edge
    a=np.array(Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(float)/255
    a=np.clip((a-0.5)*2.2+0.5,0,1)
    layers[k]=a
# split blue into H symbol vs AFIZ letters by x
xs=np.arange(W*K)[None,:]
split=None
col=layers['blue'].sum(0)
# find gap column between symbol and A: symbol occupies x<~480 in source
hx=480*K
def save(name,a,c):
    rgba=np.zeros(a.shape+(4,),np.uint8); rgba[...,:3]=(c*255).astype(np.uint8); rgba[...,3]=(a*255).astype(np.uint8)
    im=Image.fromarray(rgba); im.save(f'logo/{name}.png'); return im
save('H',layers['blue']*(xs<hx),COL['blue'])
save('AFIZ',layers['blue']*(xs>=hx),COL['blue'])
save('TECH',layers['cyan'],COL['cyan'])
save('PLUG',layers['grey'],COL['grey'])
full=Image.new('RGBA',(W*K,H*K))
for n in ['H','AFIZ','TECH','PLUG']: full=Image.alpha_composite(full,Image.open(f'logo/{n}.png'))
bb=full.getbbox(); print('bbox',bb,full.size)
full.save('logo/full.png')
bg=Image.new('RGBA',full.size,(40,40,40,255)); Image.alpha_composite(bg,full).resize((W,H)).save('logo/check_dark.png')
