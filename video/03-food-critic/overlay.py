import sys,math,random,subprocess
sys.path.insert(0,'.')
from cut import *
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F={'big':'../../skill/edit-video-storytelling/assets/fonts/besar.ttf','pen':'../../skill/edit-video-storytelling/assets/fonts/dialog.ttf'}
WHT=(255,255,255); YEL=(255,220,80)
E_=[]  # (kind, data, t0, t1)
def tx(s,x,y,size,a,b,font='big',col=WHT,rot=2.5): E_.append(('t',(s,x,y,size,font,col,rot),a,b))
def st(pts,a,b,col=YEL,w=9,dur=.4): E_.append(('s',(pts,col,w,dur),a,b))
def bez(p0,p1,p2,n=40): return [((1-u)**2*p0[0]+2*u*(1-u)*p1[0]+u*u*p2[0],(1-u)**2*p0[1]+2*u*(1-u)*p1[1]+u*u*p2[1]) for u in (i/n for i in range(n+1))]
def arrow(p0,p1,p2,a,b,**k):
    st(bez(p0,p1,p2),a,b,**k); an=math.atan2(p2[1]-p1[1],p2[0]-p1[0])
    h=[(p2[0]-46*math.cos(an+s),p2[1]-46*math.sin(an+s)) for s in (.55,-.55)]
    st([h[0],p2,h[1]],a+.38,b,dur=.15,**k)
def under(x0,x1,y,a,b,**k): st([(x0+(x1-x0)*i/40, y-(x1-x0)*.03*i/40+5*math.sin(i/6)) for i in range(41)],a,b,**k)
S=lambda n:T[n][0]; Z=lambda n:T[n][1]
def star(cx,cy,r,a,b,fill):
    p=[(cx+r*(1 if k%2==0 else .42)*math.sin(k*math.pi/5+.06),cy-r*(1 if k%2==0 else .42)*math.cos(k*math.pi/5+.06)) for k in range(11)]
    q=[]
    for m in range(10): q+=[(p[m][0]+(p[m+1][0]-p[m][0])*n/6,p[m][1]+(p[m+1][1]-p[m][1])*n/6) for n in range(6)]
    st(q+[p[0]],a,b,w=7,dur=.22)
    if fill:
        for z,f in enumerate((.76,.5,.24)): st([(cx+(x-cx)*f,cy+(y-cy)*f) for x,y in q+[p[0]]],a+.2+.08*z,b,w=9,dur=.12)
a,b=T['hook'];   tx('Food critic',1310,130,140,.05,b); tx('paling',1430,270,140,.4,b); tx('garang.',1400,405,170,.7,b,col=YEL); arrow((1480,600),(1420,700),(1290,640),1.1,b)
a,b=T['tease'];  tx('Lulus ke tak?',60,820,170,a+.3,b,col=YEL); under(80,700,1015,a+.9,b)
a,b=T['bas'];    tx('24 Dis, 11:11 malam',70,600,84,a+.2,b,'pen',YEL); tx('Doa dulu,',70,705,150,a+.8,b); tx('baru gerak.',130,850,150,a+1.3,b)
a,b=T['nasi'];   tx('Turun bas,',1290,740,120,a+.2,b); tx('terus serbu nasi.',1230,880,108,a+.7,b)
a,b=T['konon'];  tx('Konon ambil sikit...',880,40,140,a+.15,b)
a,b=T['sikit'];  tx('Ni sikit?',760,30,190,a+.05,b,col=YEL); arrow((770,220),(480,330),(230,650),a+.45,b)
a,b=T['apam'];   tx('Ini apa?',60,690,140,a+.5,b); tx('Apam. RM2 je!',60,840,150,a+1.3,b,col=YEL)
a,b=T['senyap']; tx('Dapat makanan,',1000,700,130,a+.2,b); tx('terus senyap.',1080,845,130,a+.8,b)
a,b=T['slurp'];  tx('slurrrrp...',60,820,190,a+.4,b,rot=5)
a,b=T['kerja'];  tx('Food critic',1330,690,130,a+.2,b); tx('mula kerja.',1370,830,130,a+.7,b)
a,b=T['periksa'];tx('Periksa tekstur...',50,770,120,a+.2,b); tx('mencurigakan.',90,905,120,a+1.4,b,col=YEL)
a,b=T['reject']; tx('REJECT!',1250,570,205,a+1.0,b,col=YEL,rot=5); tx('nah, ambil balik',1290,850,100,a+1.9,b,'pen')
a,b=T['kedua'];  tx('Cubaan',1430,560,150,a+.2,b); tx('kedua...',1460,710,150,a+.6,b)
a,b=T['hmm'];    tx('hmm...',1440,620,190,a+.3,b)
a,b=T['sedap'];  tx('Nah, sedap!',60,800,160,a+.3,b)
a,b=T['rating']; tx('Rating biskut:',1270,120,118,a+.2,b)
for k in range(5): star(1330+k*122,320,52,a+.8+k*.16,b,k==0)
tx('kau bagi berapa bintang?',1090,930,84,a+1.9,b,'pen',YEL)

def boil(im,seed):  # tiny pen wobble so the writing feels hand drawn
    A=np.asarray(im); h,w=A.shape; r=random.Random(seed); p1,p2=r.random()*6,r.random()*6
    yy=(1.3*np.sin(np.arange(w)/37+p1)).round().astype(int); xx=(1.3*np.sin(np.arange(h)/31+p2)).round().astype(int)
    Y=np.clip(np.arange(h)[:,None]+yy[None,:],0,h-1); X=np.clip(np.arange(w)[None,:]+xx[:,None],0,w-1)
    return Image.fromarray(A[Y,X])
P=40
class El:
    def __init__(s,k,d,a,b):
        s.k,s.a,s.b=k,a,b; s.c={}
        if k=='t':
            t,x,y,size,font,s.col,s.rot=d; f=ImageFont.truetype(F[font],size); bb=f.getbbox(t); w,h=bb[2]-bb[0],bb[3]-bb[1]
            assert all(ord(c) in f.font.__class__.__dict__ or True for c in t)
            im=Image.new('L',(w+2*P,h+2*P)); ImageDraw.Draw(im).text((P-bb[0],P-bb[1]),t,font=f,fill=255)
            s.base=im; s.xy=(x-P,y-P); s.dur=min(.75,max(.25,w/1500)); s.name=t
            if x+w>W-30 or y+h>H-20: print('OUT OF FRAME',t,x+w,y+h)
        else:
            s.pts,s.col,s.w,s.dur=d; s.rot=0; s.name='stroke'
            xs=[p[0] for p in s.pts]; ys=[p[1] for p in s.pts]; s.xy=(int(min(xs))-P,int(min(ys))-P); s.sz=(int(max(xs)-min(xs))+2*P,int(max(ys)-min(ys))+2*P)
    def alpha(s,p,v):
        if s.k=='t':
            im=boil(s.base,v)
            if p<1:
                w=im.width; e=p*(w+60); m=np.clip((e-np.arange(w))/50,0,1); im=Image.fromarray((np.asarray(im)*m[None,:]).astype(np.uint8))
            return im
        im=Image.new('L',(s.sz[0]*2,s.sz[1]*2)); n=max(2,round(p*len(s.pts))) if len(s.pts)>3 else len(s.pts)
        q=[((x-s.xy[0])*2,(y-s.xy[1])*2) for x,y in s.pts[:n]]; d=ImageDraw.Draw(im); d.line(q,fill=255,width=s.w*2,joint='curve')
        for x,y in (q[0],q[-1]): d.ellipse((x-s.w,y-s.w,x+s.w,y+s.w),fill=255)
        return boil(im.resize(s.sz,Image.LANCZOS),v)
    def draw(s,t,i):
        if not s.a<=t<s.b: return None
        p=min(1,(t-s.a)/s.dur+.05); v=(i//6)%3; key=(round(p,3),v)
        if key not in s.c:
            A=s.alpha(p,v)
            if s.rot: A=A.rotate(s.rot,expand=True,resample=Image.BICUBIC)
            sh=A.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(7))
            o=Image.new('RGBA',A.size,(12,16,10,0)); o.putalpha(sh.point(lambda q:int(q*.72)))
            l=Image.new('RGBA',A.size,s.col+(0,)); l.putalpha(A); o.alpha_composite(l)
            if len(s.c)>40: s.c.clear()
            s.c[key]=o
        return s.c[key]
ELS=[El(*e) for e in E_]
def frame(i):
    t=(i+.5)/FPS; im=Image.new('RGBA',(W,H),(0,0,0,0)); hit=False
    for e in ELS:
        o=e.draw(t,i)
        if o is not None:
            x,y=e.xy; sx,sy=max(0,-x),max(0,-y); im.alpha_composite(o.crop((sx,sy,min(o.width,W-x),min(o.height,H-y))),(max(0,x),max(0,y))); hit=True
    return im
if __name__=='__main__':
    N=round(TOTAL*FPS)
    if sys.argv[1]=='check':
        ts=[T[n][1]-.12 for n,*_ in SHOTS]
        c=Image.new('RGB',(960*2,540*8))
        for k,t in enumerate(ts):
            r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',D+'seg/cut.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
            b=Image.frombytes('RGB',(W,H),r).convert('RGBA'); b.alpha_composite(frame(int(t*FPS))); c.paste(b.convert('RGB').resize((960,540)),((k%2)*960,(k//2)*540))
        for q in range(2): c.crop((0,q*2160,1920,(q+1)*2160)).save(D+f'chk/ov{q}.jpg',quality=88)
    else:
        i0,i1,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; fo=TOTAL-.8-i0/FPS
        fd=f'fade=t=out:st={fo}:d=0.8,' if i1>=N else ''
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-ss',f'{i0/FPS:.4f}','-i',D+'seg/cut.mov','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
          '-filter_complex',f'[0:v][1:v]overlay=0:0:format=auto,{fd}format=yuv420p[v]','-map','[v]','-frames:v',str(i1-i0),
          '-c:v','libx264','-preset','fast','-threads','2','-crf','18','-maxrate','28M','-bufsize','56M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
        for i in range(i0,i1):
            try: p.stdin.write(frame(i).tobytes())
            except BrokenPipeError: break
        p.stdin.close(); sys.exit(p.wait())
