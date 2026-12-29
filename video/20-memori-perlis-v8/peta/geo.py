# the map: places, roads, heights. Units: 32 wide (west-east) x 20 deep (south-north)
import numpy as np, cv2
MW,MH=32.,20.
LOC=dict(mula=(28.3,2.9),sarapan=(23.6,9.3),getah=(26.6,13.4),tasik=(19.6,15.2),kuala=(6.9,5.9),wai=(8.2,13.7),warna=(8.0,9.4),sawah=(14.6,10.9),jeti=(12.6,15.0),pasar=(13.6,5.9),jerai=(21.0,4.2))
SEG=dict(a=[(28.3,1.9),(28.0,4.3),(26.6,6.2),(24.9,7.6),(23.4,8.2)], b=[(23.4,8.2),(25.4,8.7),(27.4,9.9),(27.9,11.2),(26.6,12.0)], c=[(26.6,12.0),(24.6,11.6),(22.4,12.2),(20.0,12.9)],
 d=[(20.0,12.9),(18.2,11.6),(17.2,9.4),(15.2,8.6),(12.6,8.5),(10.6,7.3)], k=[(7.4,4.8),(9.0,5.4),(10.6,7.3)], m=[(10.6,7.3),(11.0,8.4),(10.9,9.4)], w=[(10.9,9.4),(10.4,11.2),(8.8,12.3)], r=[(10.9,9.4),(9.8,8.5),(8.3,8.2)],
 s=[(10.9,9.4),(11.8,9.75),(12.6,9.75)], t=[(12.6,9.75),(13.6,9.75),(14.6,9.75)], u=[(12.6,9.75),(11.5,11.0),(11.6,12.5),(12.7,13.4)], p=[(10.6,7.3),(11.7,5.5),(13.6,4.7)], j=[(13.6,4.7),(15.6,4.2),(17.2,3.0),(19.0,2.2),(21.0,2.0),(22.6,2.5)])
EXTRA=[[(23.4,8.2),(20.4,8.5),(17.2,9.4)],[(26.6,12),(29,13.4),(31,13.2)],[(12.7,13.4),(16,13.6),(20.0,12.9)],[(21,2),(25,1.2),(28.3,1.9),(31,1.3)]]
ROUTE=dict(sarapan='a',getah='b',tasik='c',kuala='dK',wai='kmw',warna='Wr',sawah='Rst',jeti='Tu',pasar='USMp',jerai='j')      # capital letter = driven the other way
def spline(P,n=400):
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        t=np.linspace(0,1,60,endpoint=False)[:,None]; a,b,c,d=Q[i-1:i+3]
        o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o=np.vstack(o+[P[-1:]]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]
    u=np.linspace(0,s[-1],n); return np.c_[np.interp(u,s,o[:,0]),np.interp(u,s,o[:,1])],s[-1]
def noise(h,w,cell,oct=4,seed=0):
    r=np.random.default_rng(seed); o=np.zeros((h,w),'f4'); a=1; T=0
    for k in range(oct):
        c=cell/2**k; g=r.random((int(h/c)+4,int(w/c)+4)).astype('f4'); o+=a*cv2.resize(g,(int(g.shape[1]*c)+1,int(g.shape[0]*c)+1),interpolation=cv2.INTER_CUBIC)[:h,:w]; T+=a; a*=.5
    return o/T-.5
def grid(ppu): h,w=int(MH*ppu),int(MW*ppu); y,x=np.mgrid[0:h,0:w].astype('f4'); return (x+.5)/ppu,MH-(y+.5)/ppu     # row 0 = north
def land(ppu):      # signed: >0 land. sea on the west side
    x,y=grid(ppu); h,w=x.shape; n=noise(h,w,2.2*ppu,5,3)
    coast=5.3+.9*np.sin(y*.55+.6)+.5*np.sin(y*1.3)+2.0*n
    d=x-coast; d=np.minimum(d,np.abs(y-(10.75+.25*np.sin(x*1.4)))*1.0-.26+np.maximum(0,(x-9.6))*.6)          # river mouth at Kuala Perlis
    d=np.minimum(d,np.abs(y-(15.55+.2*np.sin(x*1.1)))-.30+np.maximum(0,(x-14.2))*.8)                          # canal at Kampung Wai
    return d
def lake(ppu):      # <0 water
    x,y=grid(ppu); n=noise(*x.shape,1.6*ppu,3,8); a=np.hypot((x-19.6)/2.9,(y-15.7)/1.55)-1+n*.45
    b=np.hypot((x-13.7)/1.35,(y-6.35)/.75)-1+n*.35
    return np.minimum(a,b)
HILL=[(6.9,16.9,1.0,1.7),(8.8,17.3,1.3,2.3),(10.6,17.6,1.0,1.6),(12.4,17.5,1.2,2.0),(14.6,17.4,.9,1.5),(16.2,18.0,1.2,1.9),(18.6,18.3,1.3,1.9),(21.0,18.2,1.2,2.1),(23.4,17.6,1.3,1.7),(25.6,17.9,1.4,2.0),(28.2,17.4,1.4,1.7),(30.0,15.6,1.1,1.3),(30.2,12.6,.9,1.0),(30.0,7.2,1.1,1.1)]
def height(ppu):
    x,y=grid(ppu); h,w=x.shape; n=noise(h,w,1.0*ppu,4,5); n2=noise(h,w,.45*ppu,3,6); z=np.zeros((h,w),'f4')
    for cx,cy,r,t in HILL:
        q=np.hypot(x-cx,(y-cy)*1.15)/r*(1+.7*n); z=np.maximum(z,t*np.clip(1-q**3.2,0,1)**.62*(1+.35*n2))
    q=np.hypot(x-20.9,(y-5.3)*1.2)/3.45*(1+.35*n); z=np.maximum(z,3.7*np.clip(1-q,0,1)**1.35*(1+.25*n2)+.25*np.clip(1-q,0,1)**.5)       # Gunung Jerai
    return z

def roads(): return [spline(P)[0] for P in list(SEG.values())+EXTRA]
def route(k,n=1200):
    P=np.vstack([(spline(SEG[c.lower()])[0])[::-1 if c.isupper() else 1] for c in ROUTE[k]]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s,i=np.unique(s,return_index=True); P=P[i]; u=np.linspace(0,s[-1],n); P=np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]
    g=int(.45/s[-1]*n); q=np.pad(P,((g*3,g*3),(0,0)),'reflect',reflect_type='odd'); k_=np.exp(-.5*(np.arange(-g*3,g*3+1)/g)**2); k_/=k_.sum(); return np.stack([np.convolve(q[:,i],k_,'valid') for i in (0,1)],1),s[-1]
