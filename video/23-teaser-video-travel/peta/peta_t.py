# one map ride:  python peta.py <leg> out.mp4   |  python peta.py <leg> still.jpg t [t ...]
import sys; sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../22-memori-perlis-v10/peta'))
import numpy as np,cv2,math,subprocess,json,os; from geo import *
S=__import__('os').environ.get('PETA_KERJA','kerja')+'/'; cv2.setNumThreads(1); FPS=30; W,H=1920,1080; SW=7680; EL=math.radians(52); D=150.; F=SW/2*D/19.2
CAM=np.array([16,10.15,0])+D*np.array([0,-math.cos(EL),math.sin(EL)]); FW=np.array([0,math.cos(EL),-math.sin(EL)]); UP=np.array([0,math.sin(EL),math.cos(EL)])
def proj(x,y,z=0): p=np.stack(np.broadcast_arrays(x,y,z),-1).astype(float)-CAM; d=p@FW; return np.stack([SW/2+p[...,0]/d*F,SW*9/32-(p@UP)/d*F],-1)
U=F/D                                      # still pixels per map unit
Zm=np.load(S+'z.npy'); hz=lambda x,y: float(Zm[min(999,max(0,int((MH-y)*50))),min(1599,max(0,int(x*50)))])
PIN=dict(hook=(15.4,19.7,-3),mula=(29.4,6.6,3),sarapan=(20.2,9.95,-3),getah=(27.0,16.7,3),tasik=(18.3,18.2,-2.5),kuala=(3.5,5.5,-4),wai=(3.9,14.6,3.5),warna=(3.3,10.0,-2.5),sawah=(15.9,11.9,3),jeti=(11.9,17.8,-3),pasar=(17.7,6.6,2.5),jerai=(24.4,4.6,-3)); PW=2.9*U
ORDER=['hook','mula','sarapan','getah','tasik','kuala','wai','warna','sawah','jeti','pasar','jerai']; PH=S+__import__('os').environ.get('GAMBAR','gambar_t')+'/'      # teaser: other pictures, the bus is closer and never stops
pinp=lambda k: proj(*PIN[k][:2])
def ease(u): u=min(1,max(0,u)); return u*u*u*(u*(6*u-15)+10)
def mips(im,n):
    o=[im]
    for _ in range(n): o.append(cv2.resize(o[-1],(o[-1].shape[1]//2,o[-1].shape[0]//2),interpolation=cv2.INTER_AREA))
    return o
def pick(m,s): k=0 if s>=.75 else min(len(m)-1,int(math.log2(1/s)+.4)); return k
BASE=None
def base():
    global BASE
    if BASE is None:
        im=cv2.imread(S+'peta.png') if os.path.exists(S+'peta.png') else cv2.resize(cv2.imread(S+'t1.png'),(SW,SW*9//16)); BASE=mips(im.astype('u1'),2)
    return BASE
def warp(dst,m,A,alpha=1.):       # layer m (mip list, BGR or BGRA) onto float dst with affine A (layer px -> screen px)
    s=math.hypot(A[0,0],A[1,0]); k=pick(m,s); q=m[k]; f=m[0].shape[1]/q.shape[1]; B=A.copy(); B[:,:2]*=f; B[:,2]+=A[:,:2]@np.array([.5*f-.5,.5*f-.5])
    h,w=q.shape[:2]; P=(B@np.array([[0,w,w,0],[0,0,h,h],[1,1,1,1]])).T; x0,y0=np.floor(P.min(0)).astype(int)-1; x1,y1=np.ceil(P.max(0)).astype(int)+2; x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0: return
    B[:,2]-=(x0,y0); r=cv2.warpAffine(q,B,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR if s*f<1.4 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT if q.shape[2]==4 else cv2.BORDER_REPLICATE)
    d=dst[y0:y1,x0:x1]
    if q.shape[2]==4: a=r[...,3:].astype('f4')*(alpha/255); d*=1-a; d+=r[...,:3].astype('f4')*alpha       # premultiplied sprites
    else: d[:]=r
def sprite(p):
    q=cv2.imread(p,-1).astype('f4'); q[...,:3]*=q[...,3:]/255; return q.clip(0,255).round().astype('u1')
_B={}
def bus(i):
    if i not in _B: _B[i]=mips(sprite(f'{S}bus/{i:03d}.png'),3) if os.path.exists(f'{S}bus/{i:03d}.png') else [np.dstack([np.full((560,560),60,'u1'),np.full((560,560),60,'u1'),np.full((560,560),220,'u1'),(cv2.ellipse(np.zeros((560,560),'u1'),((280,280),(300,110),-i*3),255,-1))])*(1)]
    return _B[i]
_C=None
def clouds():
    global _C
    if _C is None:
        _C=[]
        for k in range(4):
            q=sprite(f'{S}awan/c{k}.png') if os.path.exists(f'{S}awan/c{k}.png') else np.zeros((620,1100,4),'u1'); sh=np.zeros_like(q); sh[...,3]=(cv2.GaussianBlur(q[...,3],(0,0),26)*.34).astype('u1'); _C.append((mips(q,3),mips(sh,3)))
    return _C
CL=[(1.2,18.3,0,1.0),(12.6,19.7,1,.9),(24.6,19.4,2,1.1),(31.5,17.8,3,.9),(31.6,10.0,0,.8),(.6,1.0,1,1.1),(9.4,1.0,2,.85),(20.4,6.9,3,.62),(25.2,-1.0,1,.9),(4.3,18.9,3,.8)]
BEST=dict(sarapan='sarapan_z',tasik='tasik_z',kuala='kuala_z',warna='warna_z',jeti='jeti_z')      # the picture that stays on the map after we have been there
def polaroid(k):                   # white frame, soft shadow, red pin. returns premultiplied mips and the picture's place inside
    im=cv2.imread(PH+k+'.png'); im=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_AREA); b,bt,pad=70,70,120; h,w=1080+b+bt,1920+2*b; q=np.zeros((h+2*pad,w+2*pad,4),'f4')
    m=np.zeros(q.shape[:2],'f4'); m[pad+26:pad+h+26,pad+16:pad+w+16]=1; q[...,3]=cv2.GaussianBlur(m,(0,0),34)*150; q[pad:pad+h,pad:pad+w]=(226,240,248,255); y,x=pad+b,pad+b; q[y:y+1080,x:x+1920,:3]=im
    c=(pad+w//2,pad+16); cv2.circle(q,(c[0]+16,c[1]+22),40,(40,50,60,255),-1,cv2.LINE_AA); cv2.circle(q,c,42,(38,44,206,255),-1,cv2.LINE_AA); cv2.circle(q,(c[0]-13,c[1]-14),13,(170,176,250,255),-1,cv2.LINE_AA)
    return mips(q.clip(0,255).astype('u1'),4),(x+960-.5,y+540-.5)
TINT=dict(day=((1.0,1.0,1.0),1.0),gold=((.62,.90,1.10),1.06),night=((.66,.36,.22),1.20),dawn=((.98,.88,.92),1.02))      # BGR gains, gamma
def tint(k0,k1,u): a,b=TINT[k0],TINT[k1]; return np.array(a[0])*(1-u)+np.array(b[0])*u,a[1]*(1-u)+b[1]*u
yy,xx=np.mgrid[0:H,0:W].astype('f4'); VIG=1-.42*np.clip((np.hypot((xx-W/2)/(W*.62),(yy-H/2)/(H*.66))-.45)/.75,0,1)**1.7; TS=np.clip((np.abs(yy-H*.54)/H-.20)/.26,0,1)[...,None]**1.2
BT=60/119.98; 
LEG={  # teaser rides: (from, light at start, at end, seconds)
 'hook':(None,'day','day',5.0),'mula':('hook','day','night',4.5),'tasik':('mula','dawn','day',4.0),'kuala':('tasik','day','gold',4.5),'wai':('kuala','gold','day',4.0),'tamat':('jerai','day','night',9.0)}
GP=(16.0,10.4,11.2)                # the last big picture: centre and width in map units
def resamp(P,n=1200): d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=np.linspace(0,d[-1],n); return np.stack([np.interp(q,d,P[:,c]) for c in (0,1)],1)
class Leg:
    def __init__(s,k):
        s.k=k; s.a,s.t0,s.t1,s.T=LEG[k]; s.n=round(s.T*FPS); i=ORDER.index(k) if k in ORDER else 12; s.old=ORDER[:i]; s.pol={q:polaroid(BEST.get(q,q)) for q in s.old}; s.pol.update({k:polaroid(k)} if k in PIN else {}); s.last=polaroid(s.a+'_z') if s.a else None
        if k in ROUTE: P,L=route(k); P=resamp(P[170:]) if k=='sarapan' else P
        elif k=='hook': P,L=route('tasik')
        elif k=='mula': P=np.vstack([spline([(31.3,1.35),(30.3,1.55),(29.2,1.80),(28.7,1.98),route('sarapan')[0][60]],700)[0],route('sarapan')[0][61:170]]); P=resamp(P)
        else: P,L=route('jerai')
        s.P=P; tt=np.arange(-30,s.n+60)/FPS
        if k=='hook': a,b=-.6,s.T+.2
        elif k=='tamat': a,b=.3,s.T+.6
        elif k=='mula': a,b=1.2,s.T-1.0
        else: a,b=.45,s.T-1.15
        u=np.clip((tt-a)/(b-a),0,1); u=u if k=='hook' else np.array([ (3*z*z-2*z**3)*.55+z*.45 for z in u]); j=u*(len(P)-1); s.B=np.stack([np.interp(j,np.arange(len(P)),P[:,c]) for c in (0,1)],1); g=np.exp(-.5*(np.arange(-18,19)/8.)**2); g/=g.sum(); q=np.pad(s.B,((18,18),(0,0)),'edge'); s.C=np.stack([np.convolve(q[:,c],g,'valid') for c in (0,1)],1); s.j=j
        s.rot=0
    def at(s,A,t): f=t*FPS+30; i=int(max(0,min(len(A)-2,math.floor(f)))); w=min(1,max(0,f-i)); return A[i]*(1-w)+A[i+1]*w
    def view(s,t):
        c,w,a=s.view0(t); m=abs(math.sin(math.radians(a))); hw=w/2*(1+m*.6); hh=w*9/32*(1+m*1.9); f=lambda v,h,L: L/2 if 2*h>=L else min(L-h,max(h,v)); return np.array([f(c[0],hw,SW),f(c[1],hh,SW*9/16)]),w,a
    def view0(s,t):                    # centre (still px), width (still px), roll (deg)
        T=s.T; full=np.array([SW/2,SW*9/32]); cf=proj(*s.at(s.C,t)); wt=10.0*U
        if s.k=='sarapan': cf=cf+np.array([-120,-330])*ease((t-.9)/1.7)      # keep the restaurant's sign in the sharp part
        if s.k in ('kuala','jerai','pasar'): wt*=1+.32*math.sin(math.pi*min(1,max(0,(t-.9)/(T-2))))
        def to(c0,w0,c1,w1,u): w=w0*(w1/w0)**u; g=(w-w1)/(w0-w1) if abs(w0-w1)>1e-6 else 1-u; return c1+(np.asarray(c0)-c1)*g,w
        if s.k=='hook':                    # right behind the bus, out to the whole map, then down into the first picture
            c,w=to(cf,(8.6+.5*t)*U,full,SW*.965,ease((t-1.3)/1.5)); u=ease((t-(T-1.4))/1.4)
            if u>0: c,w=to(c,w,pinp('hook'),PW,u)
            return c,w,PIN['hook'][2]*u
        if s.k=='tamat':                   # out to everything we have seen, then along with the bus into the night
            u=ease(t/1.7); c,w=to(pinp('jerai'),PW,full,SW*.98,u); v=ease((t-2.6)/2.0)
            if v>0: c,w=to(c,w,cf+np.array([0,-1.15*U]),9.6*U,v)
            return c,w,PIN['jerai'][2]*(1-u)
        A,B=pinp(s.a),pinp(s.k); ra,rb=PIN[s.a][2],PIN[s.k][2]; w1=wt if s.k!='mula' else 15*U; u=ease(t/(1.05 if s.k!='mula' else 1.7)); w1*=1+(.9*math.sin(math.pi*u) if s.k=='mula' else 0)
        c,w=to(A,PW,cf,w1,u); r=ra*(1-u); v=ease((t-(T-1.15))/1.15)
        if v>0: c,w=to(c,w,B,PW,v); r=r+rb*v
        return c,w,r
    def shot(s,t,part=0):
        c,w,r=s.view(t); z=W/w; a=math.radians(-r); R=np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])*z       # screen = R (p-c) + centre
        def aff(px,sc,o,ang=0,par=1.):   # a layer whose point o sits on still point px
            b=math.radians(-ang); Q=np.array([[math.cos(b),-math.sin(b)],[math.sin(b),math.cos(b)]])*sc; M=R*par@Q; return np.c_[M,R*par@(np.asarray(px,float)-c)+(W/2-.5,H/2-.5)-M@np.asarray(o,float)]
        im=np.zeros((H,W,3),'f4'); warp(im,base(),aff((0,0),1,(0,0)))
        far=1-min(1,max(0,(z-1.0)/1.1))                       # clouds thin out as we dive past them
        if far>0:
            for x,y,k,sc in CL: p=proj(x+.10*(t-2),y); q=clouds()[k]; warp(im,q[1],aff(p+(-70,120),1.15*sc,(550,310)),far)
        # bus
        if True:
            p=s.at(s.B,t); e=(s.at(s.B,t+.06)-s.at(s.B,t-.06)); jj=s.at(s.j,t); i0=int(max(0,min(len(s.P)-1,jj-9))); i1=int(max(0,min(len(s.P)-1,jj+9))); d=s.P[i1]-s.P[i0]; h=math.degrees(math.atan2(d[1],d[0])); v=math.hypot(*e)
        else: p=s.P[-1]; d=s.P[-1]-s.P[-20]; h=math.degrees(math.atan2(d[1],d[0])); v=0
        zz=hz(*p)+(.012*abs(math.sin(t*17)) if v>.01 else 0); bp=proj(p[0],p[1],zz); warp(im,bus(round(h/3)%120),aff(bp,1.9*U/480*1.28,(239.5,239.5)))
        g,gm=tint(s.t0,s.t1,ease((t-.9)/(s.T-2.0))); nt=max(0,1-float(g[2])/.55) if g[2]<.55 else 0
        if (g!=1).any() or gm!=1: im=255*(np.clip(im/255,0,1)**gm)*g.astype('f4')
        if nt>0:                                              # lamps, windows and headlights after dark
            for lx,ly,lz,lr,li in ((27.65,2.45,.72,150,1.),(29.05,2.45,.72,150,1.),(26.8,3.3,.2,120,.6),(29.6,3.3,.2,120,.6),(27.5,4.3,.2,120,.5),(29.0,4.4,.2,120,.5)): glow(im,R,c,proj(lx,ly,lz),lr,li*nt)
            a2=math.radians(h); [glow(im,R,c,proj(p[0]+math.cos(a2)*q,p[1]+math.sin(a2)*q,.05),lr,li*nt) for q,lr,li in ((.68,60,.9),(1.0,110,.55),(1.4,150,.35))]
        for k in s.old+([s.k] if s.k in PIN else []):
            m,o=s.pol[k]; pp=1.
            if k==s.k:
                q=(t-(1.6 if k=='hook' else s.T-1.95))/.38
                if q<=0: continue
                q=min(1,q); pp=1+2.4*(q-1)**3+1.4*(q-1)**2
            A=aff(pinp(k),PW/1920*pp,o,PIN[k][2]); q=ease((t-.45)/.7) if k==s.a else 1       # the last picture of the scene turns into the one we keep
            if q<1: warp(im,s.last[0],A)
            if s.k=='tamat': q*=1-ease((t-2.7)/1.3)      # the pictures leave the map: room for the words
            if q>0: warp(im,m,A,q)
        # clouds, lit like the map
        if far>0:
            for x,y,k,sc in CL: p=proj(x+.10*(t-2),y); q=[[(m*np.r_[np.clip(g,0,1.0)**.8,1]).astype('u1') if (np.asarray(g)<.97).any() else m for m in z_] for z_ in clouds()[k][:1]]; full=np.array([SW/2,SW*9/32]); warp(im,q[0],aff(c+(p-c)*1.0+(p-full)*.05,1.15*sc,(550,310),par=1.22),far*.97)
        return im,z
    def gp(s):
        if not hasattr(s,'_g'): s._g=polaroid('tamat')
        return s._g
    def frame(s,i):
        t=i/FPS; _,w0,_=s.view(t-.5/FPS); _,w1,_=s.view(t+.5/FPS); c0=s.view(t-.5/FPS)[0]; c1=s.view(t+.5/FPS)[0]; mv=abs(math.log(w1/w0))*960+np.hypot(*(c1-c0))*W/w1; n=1 if mv<2.5 else (3 if mv<14 else int(min(24,max(6,mv/4.5))))
        ts=[t] if n==1 else [t+(q+.5)/n*.55/FPS-.275/FPS for q in range(n)]; o=0
        for q in ts: im,z=s.shot(q); o=o+im/n
        # miniature look: soft far and near edges, darker corners; both leave as the picture fills the screen
        e=1-s.fill(t)
        if e>.01: small=cv2.resize(o,(W//2,H//2),interpolation=cv2.INTER_AREA); bl=cv2.resize(cv2.GaussianBlur(small,(0,0),4.2),(W,H),interpolation=cv2.INTER_LINEAR); k=TS*e; o=o*(1-k)+bl*k; o=o*(1-(1-VIG[...,None])*e)
        return np.clip(o+.5,0,255).astype('u1')
    def fill(s,t):
        c,w,_=s.view(t); full=PW; return min(1,max(0,1-(w/full-1)/1.1))
def glow(im,R,c,p,r,i):
    q=R@(p-c)+(W/2,H/2); z=math.hypot(R[0,0],R[1,0]); r=r*z*1.6; x0,x1,y0,y1=int(max(0,q[0]-3*r)),int(min(W,q[0]+3*r)),int(max(0,q[1]-3*r)),int(min(H,q[1]+3*r))
    if x1<=x0 or y1<=y0: return
    X=xx[y0:y1,x0:x1]-q[0]; Y=(yy[y0:y1,x0:x1]-q[1])*1.25; g=np.exp(-(X*X+Y*Y)/(2*(r*.55)**2))[...,None]*i; im[y0:y1,x0:x1]+=g*np.array([60,150,235],'f4')*.62*(.35+im[y0:y1,x0:x1]/110)
if __name__=='__main__':
    L=Leg(sys.argv[1]); out=sys.argv[2]
    if out.endswith('.jpg'):
        F_=[cv2.resize(L.frame(round(float(t)*FPS)),(960,540),interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]; F_+=[np.zeros_like(F_[0])]*(len(F_)%2); cv2.imwrite(out,np.vstack([np.hstack(F_[i:i+2]) for i in range(0,len(F_),2)]),[1,90]); sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','10','-threads','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
    for i in range(L.n): p.stdin.write(L.frame(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
