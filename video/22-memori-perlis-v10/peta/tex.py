# paints the map sheet: colour texture + height map
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np, cv2; from geo import *
ppu=int(sys.argv[1]) if len(sys.argv)>1 else 200
x,y=grid(ppu); h,w=x.shape; C=lambda *c: np.array(c,'f4')/255
def mix(a,b,m): m=np.clip(m,0,1)[...,None]; return a*(1-m)+b*m
n1=noise(h,w,3*ppu,5,11); n2=noise(h,w,.5*ppu,4,12); n3=noise(h,w,.08*ppu,2,13)
L=land(ppu); K=lake(ppu); Z=height(ppu)
paper=mix(np.ones((h,w,3),'f4')*C(226,203,158),C(196,164,112),.5+1.6*n1+.6*n3)
g=mix(np.ones((h,w,3),'f4')*C(150,164,72),C(96,132,58),.5+2.2*n1); g=mix(g,C(190,178,92),.25+2.0*n2); g=mix(g,C(70,108,52),(Z>.08)*.75)
# paddy patches
pad=[(14.9,11.6,3.0,1.35),(23.0,15.0,2.0,1.2),(17.6,6.6,1.8,1.5),(11.2,13.9,.0,.0),(26.2,8.0,.0,.0),(29.3,10.0,1.5,1.5),(8.6,11.2,.0,.0),(24.6,5.0,.0,.0),(8.5,14.9,.0,.0)]
r=np.random.default_rng(4); pal=[C(206,190,74),C(172,186,66),C(222,200,96),C(134,166,58),C(190,176,60)]; PM=np.zeros((h,w),'f4')
for cx,cy,a,b in pad:
    if a==0: continue
    m=1-np.hypot((x-cx)/a,(y-cy)/b)**4*(1+.0*n1); m=np.clip(m*4,0,1); u=(x-cx)+.18*(y-cy); v=(y-cy)-.12*(x-cx); i=np.floor(u/.95).astype(int); j=np.floor(v/.62).astype(int)
    k=(i*7+j*13)%5; col=np.zeros((h,w,3),'f4')
    for q in range(5): col[k==q]=pal[q]
    row=.5+.5*np.sin(v*2*np.pi/.075); col=col*(.86+.18*row[...,None]); e=np.minimum(np.abs((u/.95)%1-.5),1)*0; bu=np.minimum((u/.95)%1,1-(u/.95)%1)*.95; bv=np.minimum((v/.62)%1,1-(v/.62)%1)*.62
    col=mix(col,C(112,120,52),(np.minimum(bu,bv)<.035).astype('f4')); g=mix(g,col,m); PM=np.maximum(PM,m)
sea=mix(np.ones((h,w,3),'f4')*C(44,134,146),C(24,92,120),np.clip(-L*.28,0,1)+.8*n1); sea=mix(sea,C(150,212,204),np.clip(1-np.abs(L+.10)/.16,0,1)*.75)
wv=np.sin((y+.25*np.sin(x*2.1)+.6*n2)*2*np.pi/.42); sea=mix(sea,C(120,192,192),((wv>.93)&(np.sin(x*3+7*n1+np.floor(y/.42)*2.1)>.25)&(L<-.45)).astype('f4')*.55)
t=mix(g,C(226,204,146),np.clip(1-L/.22,0,1)*(L>0)); t=np.where((L>0)[...,None],t,sea)
lk=mix(np.ones((h,w,3),'f4')*C(52,150,160),C(26,96,124),np.clip(-K*1.2,0,1)); lk=mix(lk,C(150,212,204),np.clip(1-np.abs(K+.05)/.07,0,1)*.6)
t=mix(t,C(120,142,62),np.clip(1-K/.10,0,1)*(K>0)); t=np.where((K<0)[...,None],lk,t)
# roads
def pts(P): return np.stack([P[:,0]*ppu*16,(MH-P[:,1])*ppu*16],-1).astype(int).reshape(-1,1,2)
A=roads()
def stroke(wd,al=None):
    m=np.zeros((h,w),'u1')
    for P in A: cv2.polylines(m,[pts(P)],False,255,max(1,int(wd*ppu)),cv2.LINE_AA,4)
    return m.astype('f4')/255
s0,s1=stroke(.50),stroke(.40); t=mix(t,C(196,168,108),s0*.9); t=mix(t,C(92,84,78)*1.0,s1); t=mix(t,C(120,110,100),s1*(n3+.2))
m=np.zeros((h,w),'u1')
for P in A:
    q=pts(P); st=8
    for i in range(0,len(q)-4,st): cv2.polylines(m,[q[i:i+4]],False,255,max(1,int(.035*ppu)),cv2.LINE_AA,4)
t=mix(t,C(246,226,160),m.astype('f4')/255)
# printed border: land fades to bare paper at the sheet's edge
ed=np.minimum(np.minimum(x,MW-x),np.minimum(y,MH-y)); t=mix(paper,t,np.clip((ed-.85-.35*n2)/.12,0,1))
for a,b in ((.40,.05),(.55,.02)): t=mix(t,C(110,72,40),(np.abs(ed-a)<b).astype('f4')*.85)
t=mix(t,C(120,84,44),np.clip(.35-ed,0,1)*.8); t*=(1+.10*n3+.10*n2)[...,None]
cv2.imwrite('tex.png',(np.clip(t,0,1)[...,::-1]*255).astype('u1'))
Z=np.where((L>.05)&(K>.05),Z,0)*np.clip((ed-.8)/.7,0,1); Z=Z*(1-np.clip(cv2.GaussianBlur(stroke(1.1),(0,0),.12*ppu),0,1)*.0)
np.save('z.npy',cv2.resize(Z.astype('f4'),(1600,1000),interpolation=cv2.INTER_AREA)); D=np.where((L<0)|(K<0),-.035,0).astype('f4'); np.save('wat.npy',cv2.resize(D,(1600,1000),interpolation=cv2.INTER_AREA))
np.save('mask.npy',np.stack([cv2.resize(q.astype('f4'),(1600,1000),interpolation=cv2.INTER_AREA) for q in (L,K,s0,PM,ed)]))
cv2.imwrite('tex_s.jpg',cv2.resize((np.clip(t,0,1)[...,::-1]*255).astype('u1'),(1600,1000),interpolation=cv2.INTER_AREA))
