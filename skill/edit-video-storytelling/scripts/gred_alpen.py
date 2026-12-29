"""Gred 'alpen': sinematik travel yang gelap dan hangat. GRED='alpen' dalam project.py.
Diukur daripada reel rujukan: langit biru teal, rumput dan kulit keemasan, daun hijau tua, hitam pekat, putih bersih."""
import numpy as np, cv2
from scipy.interpolate import PchipInterpolator as PC
from gred_hijau import sm, lab, ukur as _ukur

TEPI='vignette=a=PI/6.5:dither=1,'      # tepi gelap sikit, macam rujukan

def ukur(bingkai):
    S=_ukur(bingkai); S['p50']=float(np.median(np.concatenate([lab(f/255.)[:,0] for f in bingkai]))); return S

# rona masuk -> rona keluar (darjah Lab): rumput kering jadi emas, daun lebih zaitun, biru dan ungu jadi biru teal
HI=[-60,-30,  0, 25, 45, 60, 80, 95,110,125,145,165,185,205,230,255,275,300]
HO=[-52,-20, 12, 36, 52, 63, 73, 83, 97,111,126,152,192,212,230,241,250,308]
RONA=PC(HI,HO)
# kekuatan warna ikut rona keluar
KI=[-60,-20, 20, 50, 75, 95,115,135,170,210,240,265,300]
KO=[.68,.76,.94,1.05,1.16,1.10,.90,.76,.66,.88,1.08,.95,.68]
KUAT=PC(KI,KO)
# tint kawasan tanpa warna, ikut kecerahan keluar: bayang biru sejuk, tengah teal, putih bersih
NL=[0,8,16,26,38,50,62,74,86,96,100]; NA=[0,-1,-1.4,-2.4,-3.4,-4.2,-4.6,-4.4,-3,-1,0]; NB=[0,-3,-4,-5.2,-5.6,-5.8,-6.8,-7,-4,-.5,0]

def gred(rgb,S,o=None):
    """rgb 0..1 (N,3) -> rgb 0..1 (N,3)"""
    o=o or {}; P=lab(rgb); L,a,b=P.T; C=np.hypot(a,b); h=np.degrees(np.arctan2(b,a)); hw=np.where(h<-60,h+360,h)      # -60..300
    if o.get('baiki_kulit'):                                   # kulit jadi ungu di tempat teduh
        m=sm(hw,-59,-45)*(1-sm(hw,30,45))*sm(C,2.5,7); hw=hw+(42-hw)*o['baiki_kulit']*m
    # 1) kecerahan: hitam pekat tapi tak mati, tengah diturunkan, putih kekal
    p1,mid,p99=max(S['p1'],1),S['p50'],max(S['p99'],60); mid=float(np.clip(mid,p1+12,p99-14)); km=mid-.42*max(mid-24,0)
    X=[0,p1,p1+.38*(mid-p1),mid,mid+.55*(p99-mid),p99,101]; Y=[1.2,float(np.clip(p1*.45,2.6,6))]
    Y+=[Y[1]+.31*(km-Y[1]),km,0,min(p99+1,95)]; Y[5]=min(p99,92); Y[4]=km+.47*(Y[5]-km); Y.append(max(Y[5]+.5,97))
    if p99>100: X[5]=100; 
    L1=PC(X,Y)(np.clip(L,0,100.5))
    # 2) topeng lembut
    kulit=sm(hw,-22,16)*(1-sm(hw,70,88))*sm(C,2.5,11)*(1-sm(C,30,46)*(1-sm(hw,18,34)))*sm(L,18,34)
    daun=sm(hw,92,112)*(1-sm(hw,168,188))*sm(C,6,16)
    biru=sm(hw,195,222)*(1-sm(hw,280,298))*sm(C,2,16)
    # 3) kecerahan ikut warna: daun dan langit biru lebih dalam, muka simpan cahaya asal
    L2=L1-daun*(.20*L1+1)*sm(L1,14,40)-biru*.16*L1+kulit*.58*np.maximum(L-L1,0)
    L2=L2+o.get('angkat_bayang',0)*sm(L2,6,22)*(1-sm(L2,48,72))
    # 4) warna
    h2=RONA(np.clip(hw,-60,300)); h2=np.where(kulit>0,h2+(hw+3-h2)*kulit*.6,h2)
    C1=C*KUAT(np.clip(h2,-60,300)); C2=np.where(C1<34,C1,34+(C1-34)*.62)*(.62+.38*sm(L2,4,22))                # warna terang melampau ditekan
    hr=np.radians(h2); hangat=sm(.75*a+.66*b,-1.5,5)*sm(a,-3,1); t=(1-sm(C,7,20))*(1-.9*hangat)
    A=C2*np.cos(hr)+t*np.interp(L2,NL,NA); B=C2*np.sin(hr)+t*np.interp(L2,NL,NB)+1.6*kulit
    z=np.stack([L2,A,B],-1).astype(np.float32)
    return np.clip(cv2.cvtColor(z.reshape(-1,1,3),cv2.COLOR_LAB2RGB).reshape(-1,3),0,1)

def tulis_lut(laluan,S,o=None,n=49):
    v=np.linspace(0,1,n); B,G,R=np.meshgrid(v,v,v,indexing='ij'); c=gred(np.stack([R,G,B],-1).reshape(-1,3),S,o)
    with open(laluan,'w') as f: f.write(f'LUT_3D_SIZE {n}\n'); np.savetxt(f,c,fmt='%.5f')
