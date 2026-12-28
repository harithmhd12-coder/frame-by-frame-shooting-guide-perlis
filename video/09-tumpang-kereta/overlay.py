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
def emo(ch,x,y,size,a,b): E_.append(('e',(ch,x,y,size),a,b))
def bez(p0,p1,p2,n=40): return [((1-u)**2*p0[0]+2*u*(1-u)*p1[0]+u*u*p2[0],(1-u)**2*p0[1]+2*u*(1-u)*p1[1]+u*u*p2[1]) for u in (i/n for i in range(n+1))]
def arrow(p0,p1,p2,a,b,**k):
    st(bez(p0,p1,p2),a,b,**k); an=math.atan2(p2[1]-p1[1],p2[0]-p1[0])
    h=[(p2[0]-46*math.cos(an+s),p2[1]-46*math.sin(an+s)) for s in (.55,-.55)]
    st([h[0],p2,h[1]],a+.38,b,dur=.15,**k)
def under(x0,x1,y,a,b,**k): st([(x0+(x1-x0)*i/40, y-(x1-x0)*.03*i/40+5*math.sin(i/6)) for i in range(41)],a,b,**k)
S=lambda n:T[n][0]; Z=lambda n:T[n][1]

def q(s,x,y,size,a,b): tx(s,x,y,size,a,b,font='pen',rot=1)   # spoken line
a,b=T['wall'];   tx('JANGAN jalan kaki',330,60,220,a+.1,a+2.2,col=YEL); tx('kat sawah ni',620,320,170,a+.8,a+2.2); tx('sebab JAUH GILA',230,60,220,a+2.3,b,col=YEL); emo('😭',1580,50,190,a+2.9,b)
a,b=T['perlis']; tx('TUMPANG KERETA',150,50,240,a+.1,b,col=YEL); tx('kat tengah sawah',560,310,140,a+.7,b)
a,b=T['hai'];    q('"Hai, kita kat Kuala Perlis"',60,30,105,a+.1,b)
a,b=T['jalan'];  tx('Ingat DEKAT je...',1090,60,120,a+1.5,b)
a,b=T['penat'];  tx('dah SEMPUT',950,60,200,a+.1,b,col=YEL); emo('😮‍💨',1640,330,150,a+.6,b)
a,b=T['lalu'];   tx('Eh, ada KERETA!',60,40,190,a+.2,a+3.2,col=YEL); q('"Eh, BERHENTI!"',60,60,210,a+3.35,b)
a,b=T['bye'];    tx('dia LAMBAI je',60,50,200,a+.3,b,col=YEL); emo('🤣',1120,50,170,a+.9,b)
a,b=T['cuba'];   tx('Cubaan KEDUA',760,60,200,a+.1,b,col=YEL)
a,b=T['nego'];   tx('Bang, tumpang...',60,50,170,a+.1,b)
a,b=T['naik'];   tx('eh, DAPAT!',60,50,210,a+.1,b,col=YEL)
a,b=T['gerak'];  tx('ok JALAN!',60,50,200,a+.1,b)
a,b=T['driver']; tx('Tumpang orang...',60,50,150,a+.2,b); tx('AKU pulak DRIVE',60,220,170,a+1.6,b,col=YEL); emo('🤣',960,40,150,a+2.3,b)
a,b=T['kiri'];   tx('Kiri: PADI',60,50,220,a+.05,b)
a,b=T['kanan'];  tx('Kanan: PADI',60,50,220,a+.05,b)
a,b=T['depan'];  tx('Depan: PADI JUGAK',60,50,220,a+.05,b,col=YEL)
a,b=T['pokok'];  tx('Eh, ada POKOK!',480,60,190,a+.3,b,col=YEL)
a,b=T['sampai']; q('"Sampai!"',700,60,260,a+.9,b)
a,b=T['tunggu']; tx('Ada orang',1370,80,140,a+.1,b); tx('dah lama',1370,240,140,a+.5,b); tx('TUNGGU',1370,400,190,a+.8,b,col=YEL)
a,b=T['lambat']; tx('Kenapa',60,80,170,a+.2,b); tx('LAMBAT?!',60,260,205,a+.6,b,col=YEL)
a,b=T['berdua']; tx('Penat-penat',1240,30,120,a+1.4,b); tx('cari kereta...',1240,160,120,a+1.7,b); tx('last-last',640,680,130,a+2.5,b); tx('JALAN KAKI JUGAK',640,830,170,a+2.8,b,col=YEL)
a,b=T['esok'];   tx('Jauh lagi?',1080,50,150,a+.2,b); tx('DEKAT je. KONON.',660,820,190,a+1.4,b,col=YEL)
a,b=T['tamat'];  tx('Esok naik MOTOR',60,40,130,a+.1,b,col=YEL)
def boil(im,seed):  # tiny pen wobble so the writing feels hand drawn
    A=np.asarray(im); h,w=A.shape; r=random.Random(seed); p1,p2=r.random()*6,r.random()*6
    yy=(1.3*np.sin(np.arange(w)/37+p1)).round().astype(int); xx=(1.3*np.sin(np.arange(h)/31+p2)).round().astype(int)
    Y=np.clip(np.arange(h)[:,None]+yy[None,:],0,h-1); X=np.clip(np.arange(w)[None,:]+xx[:,None],0,w-1)
    return Image.fromarray(A[Y,X])
P=40
class El:
    def __init__(s,k,d,a,b):
        s.k,s.a,s.b=k,a,b; s.c={}
        if k=='e':
            ch,x,y,s.size=d; f=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109); g=Image.new('RGBA',(160,160),(0,0,0,0))
            ImageDraw.Draw(g).text((10,10),ch,font=f,embedded_color=True); s.g=g.crop(g.getbbox()); s.xy=(x-P,y-P); s.dur=.3; s.name='emoji'
        elif k=='t':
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
        if s.k=='e':  # pops in, then rocks a little like it is laughing
            if key not in s.c:
                z=max(8,int(s.size*(p*1.12 if p<.8 else .896+.104*(p-.8)/.2))); q=s.g.resize((z,z),Image.LANCZOS).rotate((-9,0,9)[v],expand=True,resample=Image.BICUBIC)
                o=Image.new('RGBA',(int(s.size*1.35)+2*P,)*2,(0,0,0,0)); at=((o.width-q.width)//2,(o.height-q.height)//2)
                m=Image.new('L',o.size); m.paste(q.getchannel('A'),at); sh=m.filter(ImageFilter.GaussianBlur(9)); o=Image.new('RGBA',o.size,(12,16,10,0)); o.putalpha(sh.point(lambda k:int(k*.6)))
                o.alpha_composite(q,at); s.c[key]=o
            return s.c[key]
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
        ts=[z for n in sys.argv[2:] for z in ((T[n][0]+T[n][1])/2,T[n][1]-.1)]
        c=Image.new('RGB',(960*2,540*(len(ts)//2)))
        for k,t in enumerate(ts):
            r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',D+'seg/cut.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
            b=Image.frombytes('RGB',(W,H),r).convert('RGBA'); b.alpha_composite(frame(int(t*FPS))); c.paste(b.convert('RGB').resize((960,540)),((k%2)*960,(k//2)*540))
        for q in range(math.ceil(c.height/3780)): c.crop((0,q*3780,1920,min((q+1)*3780,c.height))).save(D+f'chk/ov{q}.jpg',quality=88)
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
