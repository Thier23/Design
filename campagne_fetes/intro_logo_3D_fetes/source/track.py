import numpy as np, json
W,H=1920,1080
a=np.memmap('all.rgb',dtype=np.uint8,mode='r').reshape(-1,H,W,3)
def runs(v):
  r=[];s=None
  for i,x in enumerate(v):
    if x and s is None: s=i
    if not x and s is not None: r.append((s,i-1)); s=None
  if s is not None: r.append((s,len(v)-1))
  return r
def redm(f): 
  f=f.astype(int); return (f[...,0]-np.maximum(f[...,1],f[...,2]))
out={}
for i in range(200,630):
  f=a[i]; rd=redm(f[:960,450:1750])>50
  rr=[r for r in runs(rd.sum(1)>60) if r[1]-r[0]>25]
  if not rr: continue
  y0,y1=rr[-1]
  cols=rd[y0:y1+1].sum(0)>2
  cr=runs(cols)
  if not cr: continue
  px0=cr[0][0]
  # P letter = first column run; its rows
  pr=rd[:, cr[0][0]:cr[0][1]+1].sum(1)>0
  ys=np.where(pr[max(0,y0-40):y1+40])[0]+max(0,y0-40)
  out[i]=dict(y0=int(y0),y1=int(y1),px0=int(px0+450),px1=int(cr[0][1]+450),pt=int(ys.min()),pb=int(ys.max()),runs=[(int(s+450),int(e+450)) for s,e in cr])
json.dump(out,open('track.json','w'))
for i in list(range(200,300,3))+[330,400,500,629]:
  if i in out: o=out[i]; print(i,round(i/60,2),o['px0'],o['px1'],o['pt'],o['pb'],len(o['runs']),o['runs'][-1])
