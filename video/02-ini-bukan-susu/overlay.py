import sys,math,random,subprocess
sys.path.insert(0,'.')
from cut import *
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F={'big':D+'fonts/covered-by-your-grace-latin-400-normal.ttf','pen':D+'fonts/caveat-latin-700-normal.ttf'}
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
a,b=T['hook'];  tx('Ini bukan',1180,60,170,.05,b); tx('susu.',1330,220,210,.45,b,col=YEL); arrow((1560,400),(1480,760),(1060,800),.95,b)
a=S('tease');   tx('Dia nak ambil',60,690,135,a+.1,Z('drip')); tx('sendiri...',110,830,135,a+.6,Z('drip'))
a,b=T['drip'];  tx('Jadi ke tak?',1210,700,140,a+.6,b,col=YEL); under(1230,1780,870,a+1.1,b)
a,b=T['walk'];  tx('Kebun getah,',1120,610,150,a+.5,b-.1); tx('Perlis.',1190,755,150,a+1.0,b-.1); tx('25 Dis, 9:55 pagi',1190,915,84,a+1.5,b-.1,'pen',YEL)
a,b=T['pakcik'];tx('Ini Pakcik.',1230,690,150,a+.3,b); tx('cikgu kami hari ni',1250,840,88,a+.9,b,'pen',YEL); arrow((1215,780),(1120,760),(1070,600),a+1.4,b)
a,b=T['demo'];  tx('Nampak macam',60,730,125,a+.2,b); tx('senang...',110,865,125,a+.8,b)
a,b=T['sekali'];tx('Oh, dia sekali je lah?',50,740,88,a+.1,b,'pen'); tx('Sekali je tarik!',70,850,120,a+1.9,b,col=YEL)
a,b=T['s1'];    tx('1. toreh',60,690,150,a+.1,b); tx('serong',150,835,150,a+.45,b)
a,b=T['s2'];    tx('2. getah',60,690,150,a+.1,b); tx('ikut alur',130,835,150,a+.45,b)
a,b=T['s3'];    tx('3. menitik',1430,90,130,a+.1,b); tx('masuk',1500,215,130,a+.45,b); tx('cawan',1530,340,130,a+.75,b)
a,b=T['tanya']; tx('Pakcik...',60,680,130,a+.1,b); tx('boleh tak nak cuba?',60,825,92,a+.45,b,'pen'); tx('Boleh!',1450,440,180,a+2.8,b,col=YEL)
a,b=T['hulur']; tx('Pisau bertukar',60,740,125,a+.2,b); tx('tangan.',120,875,125,a+.75,b)
a,b=T['fokus']; tx('fokus...',90,790,170,a+.3,b)
a,b=T['baik'];  tx('Wah, baik',90,740,130,a+.1,b,col=YEL); tx('baik baik!',150,870,130,a+.7,b,col=YEL)
a,b=T['nipis']; tx('Tebal tak boleh.',60,720,110,a+.1,b); tx('Nipis, nipis...',100,850,140,a+1.7,b,col=YEL)
a,b=T['jadi'];  tx('JADI!',70,650,270,a+.2,b,rot=5); under(80,520,960,a+.6,b); arrow((440,650),(500,520),(655,520),a+.9,b)
a,b=T['titik']; tx('setitik...',1230,680,140,a+.1,b); tx('setitik...',1360,825,140,a+1.0,b)
a,b=T['tumbuh'];tx('Nanti kulitnya',60,740,125,a+.1,b); tx('tumbuh balik?',110,875,125,a+.7,b); tx('Ya.',860,800,190,a+2.35,b,col=YEL)
a,b=T['akhir']; tx('Ok, esok start',1090,600,130,a+.4,b); tx('keje penoreh',1130,740,130,a+1.0,b); tx('tag kawan yang kena cuba ni!',1090,910,76,a+2.5,b,'pen',YEL)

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
        ts=[S('hook')+2.4,S('tease')+1.2,S('drip')+1.9,S('walk')+3,S('pakcik')+2.6,S('demo')+2.3,S('sekali')+3,S('s1')+1.7,S('s2')+1.7,S('s3')+2,S('tanya')+3.6,S('hulur')+2,S('fokus')+2,S('baik')+1.7,S('nipis')+2.6,S('jadi')+1.9,S('titik')+2,S('tumbuh')+3,S('akhir')+3.9,S('tanya')+.7]
        c=Image.new('RGB',(960*2,540*10))
        for k,t in enumerate(ts):
            r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',D+'seg/cut.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
            b=Image.frombytes('RGB',(W,H),r).convert('RGBA'); b.alpha_composite(frame(int(t*FPS))); c.paste(b.convert('RGB').resize((960,540)),((k%2)*960,(k//2)*540))
        for q in range(2): c.crop((0,q*2700,1920,(q+1)*2700)).save(D+f'chk/ov{q}.jpg',quality=88)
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
