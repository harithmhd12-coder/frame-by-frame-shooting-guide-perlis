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
a,b=T['hook']; tx('Muka bila',60,50,150,.05,b); tx('LAUT',60,215,250,.4,b,col=YEL,rot=4); tx('HILANG',60,460,250,.75,b,col=YEL)
a,b=T['plan']; tx('Plan asal:',620,600,130,a+.9,b); tx('mancing kat laut.',480,760,170,a+1.6,b,col=YEL)
a,b=T['welcome']; m1,m2=a+2.1,a+5.05; tx('"Selamat datang ke..."',420,900,130,a+.1,m1); tx('"...apa nama tempat ni?"',380,900,130,m1+.05,m2); tx('KUALA PERLIS!',470,830,210,m2+.05,b,col=YEL)
a,b=T['batu']; tx('Batu pun',50,50,140,a+.2,b); tx('PINK...',50,205,190,a+.7,b,col=YEL)
a,b=T['suspek']; tx('SEDONDON',50,45,190,a+.05,b,col=YEL); tx('dengan batu',60,230,122,a+.45,b); emo('\U0001F923',765,55,150,a+.85,b)
a,b=T['panjat']; tx('Semangat panjat',60,40,140,a+.2,b); tx('nak tengok laut...',60,195,140,a+.9,b)
a,b=T['surut']; r=a+2.75; tx('Sikit lagi...',980,60,130,a+.2,r-.1); tx('sikit lagi...',1080,220,130,a+1.2,r-.1); tx('LAH.',90,60,230,r+.1,b,col=YEL,rot=4); tx('Air surut!',90,300,190,r+.7,b)
a,b=T['jalan']; tx('Laut kat sini',60,50,140,a+.2,b); tx('boleh jalan kaki.',60,205,150,a+.8,b,col=YEL)
a,b=T['lopak']; tx('Tinggal lopak je.',60,50,150,a+.2,b); tx('ikan pun dah balik',90,215,110,a+.9,b,'pen',YEL)
a,b=T['planb']; tx('Plan B:',1000,50,150,a+.1,b); tx('dukung baby.',1000,215,160,a+.6,b,col=YEL)
a,b=T['siluet']; tx('"Tak siluet ke?"',900,40,130,a+.1,a+1.45); tx('"Takde siluet ni."',900,40,130,a+1.5,b,col=YEL)
a,b=T['makan']; tx('Plan C:',560,880,150,a+.1,b); tx('MAKAN.',980,835,210,a+.6,b,col=YEL)
a,b=T['vibes']; tx('Laut takde,',35,230,105,a+.1,b); tx('vibes ada.',35,355,115,a+.7,b,col=YEL)
a,b=T['sunset']; tx('Tapi sunset dia...',60,50,150,a+.3,b); tx('okay, dimaafkan.',60,850,170,a+1.4,b,col=YEL)
a,b=T['skor']; tx('Kuala Perlis pun',90,50,150,a+.2,b); tx('KUMPAU',90,215,310,a+.7,b,col=YEL,rot=4); emo('\U0001F923',1060,190,310,a+1.2,b)
tx('lain kali check air pasang dulu lah',130,880,110,a+1.8,b,'pen')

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
        ts=[T[n][1]-.12 for n,*_ in SHOTS]
        c=Image.new('RGB',(960*2,540*9))
        for k,t in enumerate(ts):
            r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',D+'seg/cut.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
            b=Image.frombytes('RGB',(W,H),r).convert('RGBA'); b.alpha_composite(frame(int(t*FPS))); c.paste(b.convert('RGB').resize((960,540)),((k%2)*960,(k//2)*540))
        for q in range(2): c.crop((0,q*2700,1920,min((q+1)*2700,c.height))).save(D+f'chk/ov{q}.jpg',quality=88)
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
