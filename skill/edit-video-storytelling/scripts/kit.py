#!/usr/bin/env python3
"""Handwriting storytelling video kit. Run:  python3 -I kit.py <command> <project folder> ...

  new    P                      make the folders and a starter project.py
  look   P                      list every clip, make contact sheets and sound files
  look   P clip.mp4:10:20 ...   closer look: 10 pictures from second 10 to 20 (chk/near.jpg)
  hear   P NAME [--big] f:0:12  write down speech in clip f, seconds 0-12  (cut:... = the rough cut)
  cut    P [shot ...]           build the rough cut (or only re-encode the shots named)
  check  P [shot ...]           draw captions on 2 frames a shot + warn about edges and overlaps
  final  P "/path/Video name"   full file + "- share" file, then test both
"""
import sys,os,math,json,random,shutil,subprocess,wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
W,H,FPS=1920,1080,30
HERE=Path(__file__).resolve().parent
FONT={'big':HERE.parent/'assets/fonts/besar.ttf','pen':HERE.parent/'assets/fonts/dialog.ttf'}
WHT,YEL=(255,255,255),(255,220,80)
VID={'.mp4','.mov','.m4v','.mts','.avi','.mkv'}
CORES=max(1,min(4,os.cpu_count() or 1))
TAG=['-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709']
def run(*a,**k): return subprocess.run([str(x) for x in a],capture_output=True,**k)
def ff(*a):
    r=run('ffmpeg','-v','error','-y',*a,text=True)
    if r.returncode or r.stderr.strip(): print('ffmpeg:',r.stderr.strip()[-400:])
    if r.returncode: sys.exit(1)
def info(f):
    j=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',f).stdout or '{}')
    v=next((s for s in j.get('streams',[]) if s['codec_type']=='video'),None)
    if not v: return None
    rot=next((int(d['rotation']) for d in v.get('side_data_list',[]) if 'rotation' in d),0)
    w,h=v['width'],v['height']
    al=[s for s in j['streams'] if s['codec_type']=='audio']   # iPhones add a spatial track ffmpeg cannot read: skip it
    au=[k for k,s in enumerate(al) if s.get('codec_name','unknown') not in ('unknown','none','apac')]
    if rot%180: w,h=h,w                       # ffmpeg turns the picture itself, so sizes are as seen
    return dict(w=w,h=h,dur=float(j['format'].get('duration',0)),trc=v.get('color_transfer','?'),audio=bool(au),track=au[0] if au else 0)

# ---------- project ----------
class Proj:
    def __init__(s,p,need=True):
        s.d=Path(p).resolve(); s.E=[]; s.f=s.d/'project.py'
        if not need: return
        s.ns={'tx':s.tx,'q':s.q,'emo':s.emo,'line':s.line,'arrow':s.arrow,'under':s.under,'WHT':WHT,'YEL':YEL}
        exec(compile(s.f.read_text(),str(s.f),'exec'),s.ns)
        FONT.update({k:s.d/v for k,v in s.ns.get('FONT',{}).items()}); El.still=s.print=s.ns.get('PRINT',False)      # PRINT: straight printed type, no pen wobble
        s.shots=s.ns['SHOTS']; s.aud=s.ns.get('AUD',{}); s.turn=s.ns.get('TURN',{}); s.T={}; t=0
        for x in s.shots:
            if x[0] in s.T: sys.exit(f'shot name used twice: {x[0]}')
            s.T[x[0]]=(t/FPS,(t+round(x[3]*FPS))/FPS); t+=round(x[3]*FPS)
        s.n=t; s.total=t/FPS
    # captions; every one returns its right edge, so an emoji can be placed next to the words
    def tx(s,t,x,y,size,a,b,font='big',col=WHT,rot=2.5):
        if s.print: rot=0
        s.E.append(('t',(t,x,y,size,font,col,rot),a,b)); return x+int(_font(font,size).getlength(t))
    def q(s,t,x,y,size,a,b): return s.tx(t,x,y,size,a,b,font='pen',rot=1)
    def emo(s,ch,x,y,size,a,b): s.E.append(('e',(ch,x,y,size),a,b)); return x+size
    def line(s,pts,a,b,col=YEL,w=9,dur=.4): s.E.append(('s',(pts,col,w,dur),a,b))
    def arrow(s,p0,p1,p2,a,b,**k):
        s.line([((1-u)**2*p0[0]+2*u*(1-u)*p1[0]+u*u*p2[0],(1-u)**2*p0[1]+2*u*(1-u)*p1[1]+u*u*p2[1]) for u in (i/40 for i in range(41))],a,b,**k)
        an=math.atan2(p2[1]-p1[1],p2[0]-p1[0]); h=[(p2[0]-46*math.cos(an+z),p2[1]-46*math.sin(an+z)) for z in (.55,-.55)]
        s.line([h[0],p2,h[1]],a+.38,b,dur=.15,**k)
    def under(s,x0,x1,y,a,b,**k): s.line([(x0+(x1-x0)*i/40,y-(x1-x0)*.03*i/40+5*math.sin(i/6)) for i in range(41)],a,b,**k)
    def layers(s):
        s.E.clear(); s.ns['captions'](s.T); return [El(*e) for e in s.E]

# ---------- picture and sound ----------
def tonemap(trc):   # HDR phone clips -> normal video, so the colours look like the phone shows them. Not a grade.
    tin={'arib-std-b67':'arib-std-b67','smpte2084':'smpte2084'}.get(trc)
    return f'zscale=tin={tin}:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=150,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,' if tin else ''
def unlog(x,lo,hi,sat=1.9,up=1):   # flat log footage -> normal contrast and colour, before the grade. x: 0..1, any shape ending in rgb
    import numpy as np
    y=np.clip((x-lo)/(hi-lo),0,1.2)**(1/up); y=np.where(y<.5,.5*(2*y)**1.25,y); y=np.where(y>.72,.72+.28*(1-np.exp(-(y-.72)/.28)),y)
    l=(y@np.array([.2126,.7152,.0722]))[...,None]; return np.clip(l+(y-l)*sat,0,1)
def gred(P,s,i,pre):   # GRED=True in project.py: the poskad-hijau grade; GRED='alpen': gred_alpen.py. One fixed table per shot, measured from four of its pictures
    sys.path.insert(0,str(HERE)); import numpy as np, importlib; g=P.ns['GRED']; G=importlib.import_module('gred_'+(g if isinstance(g,str) else 'hijau'))
    if i['trc']=='arib-std-b67': pre='setparams=color_trc=bt709,zscale=tin=bt709:min=2020_ncl:pin=2020:t=bt709:m=bt709:p=bt709,'+pre   # reads phone HDR the way that skill does
    else: pre=tonemap(i['trc'])+pre
    n,f,a,d=s[:4]; F=[]
    for u in np.linspace(a+.05,a+max(d-.1,.06),4):
        r=run('ffmpeg','-v','error','-ss',f'{u:.3f}','-i',P.d/'src'/f,'-frames:v','1','-vf',pre+'scale=480:270:in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-').stdout
        if len(r)==480*270*3: F.append(np.frombuffer(r,np.uint8).reshape(270,480,3))
    o=dict(P.ns.get('GRED_OPT',{}).get(n,{})); up=o.pop('terang',1); rata='gradfun=4:24,' if o.pop('langit_rata',0) else ''; lut=P.d/f'seg/{n}.cube'
    if f in P.ns.get('LOG',()):
        lo,hi=np.percentile(np.stack(F),[.5,99.5])/255; M=G.ukur([(unlog(x/255,lo,hi,up=up)*255).round().astype('u1') for x in F])
        v=np.linspace(0,1,49); b,g,r=np.meshgrid(v,v,v,indexing='ij')           # both steps go into this shot's own table
        with open(lut,'w') as w: w.write('LUT_3D_SIZE 49\n'); np.savetxt(w,G.gred(unlog(np.stack([r,g,b],-1).reshape(-1,3),lo,hi,up=up),M,o),fmt='%.5f')
    else: G.tulis_lut(lut,G.ukur(F),o,33)
    return pre+FILL.replace('flags=lanczos','flags=lanczos:in_color_matrix=bt709:in_range=tv')+f"format=gbrp,lut3d='{lut}':interp=tetrahedral,{rata}{getattr(G,'TEPI','')}scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
FILL='scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,'
def shot(P,k):
    s=P.shots[k]; n,f,a,d=s[:4]; fr=round(d*FPS); d=fr/FPS; snd=P.aud.get(n)
    if a is None:                              # photo: box = centre x, centre y, width; sound = (clip, start)
        from PIL import Image,ImageOps
        im=ImageOps.exif_transpose(Image.open(P.d/'src'/f)).convert('RGB'); cx,cy,w=s[4] if len(s)>4 and s[4] else (im.width/2,im.height/2,min(im.width,im.height*16/9)); h=w*9/16
        x=min(max(cx-w/2,0),im.width-w); y=min(max(cy-h/2,0),im.height-h); png=P.d/f'seg/{n}.png'
        im.resize((W,H),Image.LANCZOS,box=(x,y,x+w,y+h)).save(png)
        inp=['-loop','1','-framerate',FPS,'-i',png]; m=None; vf='scale=out_color_matrix=bt709:out_range=tv,'
    else:
        p=P.d/'src'/f; i=info(p)
        if not i: return f'{n}: cannot read {f}'
        inp=['-ss',a,'-i',p]; m=f"0:a:{i['track']}" if i['audio'] else None
        if a+d>i['dur']+.05: return f'{n}: {f} is only {i["dur"]:.1f}s long, the shot ends at {a+d:.1f}s'
        pre=(P.turn[f]+',' if f in P.turn else '')+('crop=%d:%d:%d:%d,'%(s[4][2],s[4][3],s[4][0],s[4][1]) if len(s)>4 and s[4] else '')
        vf=gred(P,s,i,pre) if P.ns.get('GRED') and f not in P.ns.get('SIAP',()) else tonemap(i['trc'])+pre+FILL
    if snd: inp+=['-ss',snd[1],'-i',P.d/'src'/snd[0]]; m=f"1:a:{(info(P.d/'src'/snd[0]) or {}).get('track',0)}"
    if not m: inp+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']; m='1:a:0'
    r=run('ffmpeg','-v','error','-y',*inp,'-map','0:v:0','-map',m,'-t',d,'-vf',vf+f'fps={FPS},setsar=1,format=yuv420p',
      '-af',f"aresample=48000,volume={P.ns.get('GAIN',{}).get(n,0)}dB,alimiter=limit=0.89:level=disabled:latency=1,apad,atrim=0:{d},afade=t=in:d=0.03,afade=t=out:st={d-.04}:d=0.04",'-ac','2','-frames:v',fr,
      '-c:v','libx264','-preset','veryfast','-crf','12','-threads','2',*TAG,'-color_range','tv','-video_track_timescale','30000','-c:a','pcm_s16le',P.d/f'seg/{n}.mov',text=True)
    return f'{n}: {r.stderr[-300:]}' if r.returncode or r.stderr.strip() else None
def tulis_wav(o,x,R=48000):
    import numpy as np
    with wave.open(str(o),'w') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(x,-.97,.97)*32767).astype('<i2').tobytes())
def cakap(P,T,R=48000):   # when somebody speaks: voice detection on the film's own sound, plus every caption in "quotes"
    import numpy as np
    x=T[:len(T)//3*3].mean(1).reshape(-1,3).mean(1).astype('f4'); O=[]
    try:
        if not P.ns.get('MUZIK_OPT',{}).get('vad',True): raise StopIteration          # 'vad':False = only the quoted captions count (short, fast films)
        from faster_whisper.vad import get_speech_timestamps,VadOptions
        O=[(q['start']/16000,q['end']/16000) for q in get_speech_timestamps(x,VadOptions(threshold=.35,min_speech_duration_ms=150,min_silence_duration_ms=300,speech_pad_ms=60))]
    except StopIteration: pass
    except ImportError: print('no faster_whisper: the music follows the captions only')
    P.E.clear(); P.ns['captions'](P.T)
    O+=[(float(a),float(b)) for k,z,a,b in P.E if k=='t' and '"' in z[0]]
    return sorted(O)
def muzik(P,T,R=48000):   # MUZIK in project.py: {shot where the song starts: (file in src/, second to start from)}. MUZIK_DIAM: shots that have a song of their own
    import numpy as np
    M=list(P.ns['MUZIK'].items()); O=P.ns.get('MUZIK_OPT',{}); N=len(T); r=100; n=N*r//R+2; t=np.arange(n)/r; S=cakap(P,T)
    lev=lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
    v=[lev(T[int(a*R):int(b*R)]) for a,b in S if b-a>.4]; v=float(np.median(v)) if v else -21.; buka,rendah=v+O.get('buka',1.5),v+O.get('cakap',-16)      # dB: between the talking, under the talking
    J=[]
    for a,b in S:                                                  # gaps shorter than 1.4 s stay low: the music does not pump
        if J and a-J[-1][1]<O.get('rapat',1.4): J[-1][1]=max(J[-1][1],b)
        else: J.append([a,b])
    g=np.full(n,buka)
    for a,b in J:                                                  # down in .45 s before the first word, back up in 1.1 s after the last one
        u=np.minimum(np.clip((t-(a-.55))/.45,0,1),np.clip((b+.25+1.1-t)/1.1,0,1)); u=u*u*(3-2*u); g=np.minimum(g,buka+(rendah-buka)*u)
    D=np.ones(n)
    for q in P.ns.get('MUZIK_DIAM',()): a,b=P.T[q]; D=np.minimum(D,1-np.clip(np.minimum((t-(a-.5))/.5,(b+.5-t)/.5),0,1))
    G=10**(g/20)*D; o=np.zeros((N,2),'f4')
    for i,(k,(f,s)) in enumerate(M):
        a=P.T[k][0]; b=P.T[M[i+1][0]][0]+.5 if i+1<len(M) else P.total; L=b-a
        x=np.frombuffer(run('ffmpeg','-v','error','-ss',s,'-i',P.d/'src'/f,'-t',L,'-ac','2','-ar',R,'-f','f32le','-').stdout,'<f4').reshape(-1,2).copy(); x/=10**(lev(x)/20)       # every song equally loud
        if len(x)<(L-.6)*R: print(f'song {f} is {L-len(x)/R:.1f}s too short from {k}')
        w=np.arange(len(x))/R; x*=(np.clip(w/.25,0,1)*(np.clip((L-w)/1.0,0,1) if i+1<len(M) else 1))[:,None]; j=round(a*R); x=x[:N-j]; o[j:j+len(x)]+=x
    latar=10**(O.get('latar',-4)/20*np.clip((g-rendah)/(buka-rendah),0,1)*D)          # the place itself steps back a little where only the music plays
    y=T*np.interp(np.arange(N)/R,t,latar)[:,None].astype('f4')+o*np.interp(np.arange(N)/R,t,G)[:,None].astype('f4')
    pk=np.abs(y[:N//480*480]).reshape(-1,480,2).max((1,2)); pk=np.array([pk[max(0,i-2):i+3].max() for i in range(len(pk))]); h=np.minimum(1,.80/np.maximum(pk,1e-6))      # room for the AAC encoder's overshoot
    h=np.convolve(np.pad(h,3,'edge'),np.ones(7)/7,'valid'); y*=np.interp(np.arange(N)/480-.5,np.arange(len(h)),h)[:,None].astype('f4')
    c=sum(b-a for a,b in J); print(f'music: speech {v:.0f} dB, music {buka:.0f} dB alone and {rendah:.0f} dB under talking ({c:.0f}s of {P.total:.0f}s)')
    np.save(P.d/'txt/muzik_gain.npy',np.c_[t,g,D]); return y
def bunyi(P):   # EKOR in project.py: one sound track for the whole film. A word that is still being said at a cut runs on a little under the next shot
    import numpy as np
    E,Q,G=P.ns['EKOR'],P.ns.get('HENTI',{}),P.ns.get('GAIN',{}); R=48000
    def one(k):
        n,f,a,d=P.shots[k][:4]; d=round(d*FPS)/FPS; f,a=P.aud.get(n,(f,a)); e=E.get(n,E.get('*',.2))
        if k+1<len(P.shots):                       # the next shot goes on in the same sound: no overlap, no fade
            m,g,b,_=P.shots[k+1][:4]; g,b=P.aud.get(m,(g,b)); on=g==f and b is not None and a is not None and abs(b-a-d)<.02
        else: on=False
        j=0; p=P.d/'src'/f; al=[] if a is None else [x for x in json.loads(run('ffprobe','-v','error','-show_streams','-of','json',p).stdout or '{}').get('streams',[]) if x['codec_type']=='audio']; ok=[i for i,x in enumerate(al) if x.get('codec_name','unknown') not in ('unknown','none','apac')]
        if not ok: return k,np.zeros((0,2),'f4'),on
        e=0 if on or n in Q else e; x=np.frombuffer(run('ffmpeg','-v','error','-ss',a,'-i',p,'-map',f'0:a:{ok[0]}','-t',d+e,'-af',f"aresample={R},volume={G.get(n,0)}dB,alimiter=limit=0.89:level=disabled:latency=1",'-ac','2','-f','f32le','-').stdout,'<f4').reshape(-1,2).copy()
        t=np.arange(len(x))/R
        if n in Q: x*=np.clip((Q[n]+.06-t)/.12,.0,1)[:,None]
        elif e and len(x)>d*R: x[int(d*R):]*=np.linspace(1,0,len(x)-int(d*R))[:,None]**1.5
        return k,x,on
    with ThreadPoolExecutor(CORES) as ex: A=list(ex.map(one,range(len(P.shots))))
    T=np.zeros((round(P.total*R)+R*2,2),'f4'); was=False; f=int(.03*R)
    for k,x,on in A:
        i=round(P.T[P.shots[k][0]][0]*R)
        if len(x)>2*f:
            if not was: x[:f]*=np.linspace(0,1,f)[:,None]
            if not on: x[-f:]*=np.linspace(1,0,f)[:,None]
            T[i:i+len(x)]+=x[:len(T)-i]
        was=on
    if 'MUZIK' in P.ns: tulis_wav(P.d/'seg/suara.wav',T[:round(P.total*R)]); T=muzik(P,T)
    o=P.d/'seg/bunyi.wav'
    with wave.open(str(o),'w') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(T[:round(P.total*R)],-.97,.97)*32767).astype('<i2').tobytes())
    return o
def cut(P,names):
    ks=[k for k,s in enumerate(P.shots) if not names or s[0] in names or not (P.d/f'seg/{s[0]}.mov').exists()]
    with ThreadPoolExecutor(CORES) as ex: bad=[x for x in ex.map(lambda k:shot(P,k),ks) if x]
    if bad: print(*bad,sep='\n'); sys.exit(1)
    (P.d/'seg/list.txt').write_text(''.join(f"file '{s[0]}.mov'\n" for s in P.shots))
    if 'EKOR' in P.ns: ff('-f','concat','-safe','0','-i',P.d/'seg/list.txt','-i',bunyi(P),'-map','0:v','-map','1:a','-c','copy',P.d/'seg/cut.mov')
    else: ff('-f','concat','-safe','0','-i',P.d/'seg/list.txt','-c','copy',P.d/'seg/cut.mov')
    got=int(run('ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',P.d/'seg/cut.mov',text=True).stdout.strip().strip(','))
    if got!=P.n: sys.exit(f'rough cut has {got} frames, wanted {P.n}: run "cut" again with no shot names')
    row=math.ceil(P.total*1.5/8)
    ff('-i',P.d/'seg/cut.mov','-vf',f'fps=1.5,scale=384:-2,tile=8x{row}','-frames:v','1',P.d/'chk/timeline.jpg')
    ff('-i',P.d/'seg/cut.mov','-ac','1','-ar','16000',P.d/'txt/cut.wav')
    print(f'{P.total:.1f}s, {P.n} frames ->',P.d/'chk/timeline.jpg')
    for n,(a,b) in P.T.items(): print(f'  {n:12s}{a:7.2f} -{b:7.2f}')

# ---------- handwriting ----------
_F={}
def _font(k,size):
    from PIL import ImageFont
    if (k,size) not in _F: _F[k,size]=ImageFont.truetype(str(FONT[k]),size)
    return _F[k,size]
def _emoji():
    from PIL import ImageFont
    p='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
    if not os.path.exists(p): p=run('fc-match','-f','%{file}','Noto Color Emoji',text=True).stdout
    if 'moji' not in p: sys.exit('emoji font missing: apt-get install -y fonts-noto-color-emoji')
    return ImageFont.truetype(p,109)
PAD=40
class El:   # one caption: written on from left to right, then it wobbles a little like real pen
    def __init__(s,k,d,a,b):
        from PIL import Image,ImageDraw
        s.k,s.a,s.b=k,a,b; s.c={}
        if k=='e':
            ch,x,y,s.size=d; g=Image.new('RGBA',(300,170),(0,0,0,0)); ImageDraw.Draw(g).text((10,10),ch,font=_emoji(),embedded_color=True)
            s.g=g.crop(g.getbbox()); s.xy=(x-PAD,y-PAD); s.dur=.3; s.name=ch
        elif k=='t':
            t,x,y,size,font,s.col,s.rot=d; f=_font(font,size); bb=f.getbbox(t); w,h=bb[2]-bb[0],bb[3]-bb[1]
            none=bytes(f.getmask('\uffff')); miss=[c for c in t if c!=' ' and bytes(f.getmask(c))==none]
            s.miss=miss
            s.base=Image.new('L',(w+2*PAD,h+2*PAD)); ImageDraw.Draw(s.base).text((PAD-bb[0],PAD-bb[1]),t,font=f,fill=255)
            s.xy=(x-PAD,y-PAD); s.dur=min(.75,max(.25,w/1500)); s.name=t
        else:
            s.pts,s.col,s.w,s.dur=d; s.rot=0; s.name='line'; xs=[p[0] for p in s.pts]; ys=[p[1] for p in s.pts]
            s.xy=(int(min(xs))-PAD,int(min(ys))-PAD); s.sz=(int(max(xs)-min(xs))+2*PAD,int(max(ys)-min(ys))+2*PAD)
    def boil(s,im,seed):
        if s.still: return im
        import numpy as np
        from PIL import Image
        A=np.asarray(im); h,w=A.shape; r=random.Random(seed); p1,p2=r.random()*6,r.random()*6
        yy=(1.3*np.sin(np.arange(w)/37+p1)).round().astype(int); xx=(1.3*np.sin(np.arange(h)/31+p2)).round().astype(int)
        return Image.fromarray(A[np.clip(np.arange(h)[:,None]+yy[None,:],0,h-1),np.clip(np.arange(w)[None,:]+xx[:,None],0,w-1)])
    def alpha(s,p,v):
        import numpy as np
        from PIL import Image,ImageDraw
        if s.k=='t':
            im=s.boil(s.base,v)
            if p<1:
                w=im.width; m=np.clip((p*(w+60)-np.arange(w))/50,0,1); im=Image.fromarray((np.asarray(im)*m[None,:]).astype(np.uint8))
            return im
        im=Image.new('L',(s.sz[0]*2,s.sz[1]*2)); n=max(2,round(p*len(s.pts))) if len(s.pts)>3 else len(s.pts)
        z=[((x-s.xy[0])*2,(y-s.xy[1])*2) for x,y in s.pts[:n]]; d=ImageDraw.Draw(im); d.line(z,fill=255,width=s.w*2,joint='curve')
        for x,y in (z[0],z[-1]): d.ellipse((x-s.w,y-s.w,x+s.w,y+s.w),fill=255)
        return s.boil(im.resize(s.sz,Image.LANCZOS),v)
    def draw(s,t,i):
        from PIL import Image,ImageFilter
        if not s.a<=t<s.b: return None
        p=min(1,(t-s.a)/s.dur+.05); v=(i//6)%3; key=(round(p,3),v)
        if key in s.c: return s.c[key]
        if s.k=='e':                           # pops in, then rocks as if it is laughing
            z=max(8,int(s.size*(p*1.12 if p<.8 else .896+.104*(p-.8)/.2))); g=s.g.resize((z,z),Image.LANCZOS).rotate((-9,0,9)[v],expand=True,resample=Image.BICUBIC)
            size=(int(s.size*1.35)+2*PAD,)*2; at=((size[0]-g.width)//2,(size[1]-g.height)//2)
            m=Image.new('L',size); m.paste(g.getchannel('A'),at); o=Image.new('RGBA',size,(12,16,10,0)); o.putalpha(m.filter(ImageFilter.GaussianBlur(9)).point(lambda k:int(k*.6))); o.alpha_composite(g,at)
        else:
            A=s.alpha(p,v)
            if s.rot: A=A.rotate(s.rot,expand=True,resample=Image.BICUBIC)
            o=Image.new('RGBA',A.size,(12,16,10,0)); o.putalpha(A.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(7)).point(lambda z:int(z*.72)))
            l=Image.new('RGBA',A.size,s.col+(0,)); l.putalpha(A); o.alpha_composite(l)
        if len(s.c)>40: s.c.clear()
        s.c[key]=o; return o
    def mask(s):                               # solid pixels at rest, on a canvas with room around the frame
        import numpy as np
        M=np.zeros((H+800,W+1600),bool); t=(s.a+s.dur+s.b)/2 if s.b>s.a+s.dur else s.b-.001; o=np.asarray(s.draw(t,0).getchannel('A'))>200
        y,x=s.xy[1]+400,s.xy[0]+800; y0,x0=max(0,y),max(0,x); o=o[y0-y:,x0-x:]; h=min(o.shape[0],M.shape[0]-y0); w=min(o.shape[1],M.shape[1]-x0)
        if h>0 and w>0: M[y0:y0+h,x0:x0+w]=o[:h,:w]
        return M
def frame(els,i):
    from PIL import Image
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    for e in els:
        o=e.draw((i+.5)/FPS,i)
        if o is not None:
            x,y=e.xy; sx,sy=max(0,-x),max(0,-y)
            if x<W and y<H and o.width>sx and o.height>sy: im.alpha_composite(o.crop((sx,sy,min(o.width,W-x),min(o.height,H-y))),(max(0,x),max(0,y)))
    return im
def lint(els,T,edge=None):
    ex,ey=edge or (20,14)
    import numpy as np
    bad=0; M=[]
    for e in els:
        if getattr(e,'miss',None): print(f'NOT IN FONT  "{e.name}": {e.miss}'); bad+=1
        if e.b-e.a<e.dur+.5: print(f'TOO SHORT    "{e.name}" shows {e.b-e.a:.1f}s ({e.a:.1f}s)'); bad+=1
        m=e.mask(); ys,xs=np.where(m); M.append(m)
        if len(xs) and (xs.min()-800<ex or xs.max()-800>W-ex or ys.min()-400<ey or ys.max()-400>H-ey):
            print(f'OFF THE EDGE "{e.name}" x {xs.min()-800}..{xs.max()-800} ({ex}..{W-ex}), y {ys.min()-400}..{ys.max()-400} ({ey}..{H-ey})'); bad+=1
    for i in range(len(els)):
        for j in range(i):
            if els[i].k!='s' and els[j].k!='s' and min(els[i].b,els[j].b)-max(els[i].a,els[j].a)>.05:
                n=int((M[i]&M[j]).sum())
                if n>60: print(f'OVERLAP      "{els[j].name}" and "{els[i].name}" ({n} pixels)'); bad+=1
    print('captions: edges, overlaps and reading time OK' if not bad else f'{bad} caption problem(s)'); return bad
def check(P,names):
    from PIL import Image
    names=names or list(P.T)
    for n in names:
        if n not in P.T: sys.exit(f'no shot called {n}')
    els=P.layers(); lint(els,P.T,P.ns.get('EDGE')); ts=[z for n in names for z in ((P.T[n][0]+P.T[n][1])/2,P.T[n][1]-.1)]
    def grab(t):
        i=int(t*FPS); r=run('ffmpeg','-v','error','-ss',i/FPS,'-i',P.d/'seg/cut.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-').stdout
        return i,Image.frombytes('RGB',(W,H),r).convert('RGBA')
    with ThreadPoolExecutor(CORES) as ex: G=list(ex.map(grab,ts))
    for z in range(0,len(ts),12):
        c=Image.new('RGB',(1920,540*((min(12,len(ts)-z)+1)//2)))
        for k,(i,b) in enumerate(G[z:z+12]): b.alpha_composite(frame(els,i)); c.paste(b.convert('RGB').resize((960,540)),(k%2*960,k//2*540))
        o=P.d/f'chk/captions{z//12}.jpg'; c.save(o,quality=88); print(o,'<-',*names[z//2:z//2+6])
def part(P,i0,i1,out):
    els=P.layers(); fo=P.total-.8-i0/FPS; fade=f'fade=t=out:st={fo}:d=0.8,' if i1==P.n else ''
    p=subprocess.Popen([str(x) for x in ['ffmpeg','-v','error','-y','-ss',f'{i0/FPS:.5f}','-i',P.d/'seg/cut.mov','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',FPS,'-i','-',
      '-filter_complex',f'[0:v][1:v]overlay=0:0:format=auto,{fade}format=yuv420p[v]','-map','[v]','-frames:v',i1-i0,'-c:v','libx264','-preset','fast','-threads','2','-crf','18','-maxrate','28M','-bufsize','56M',*TAG,out]],stdin=subprocess.PIPE)
    for i in range(i0,i1):
        try: p.stdin.write(frame(els,i).tobytes())
        except BrokenPipeError: break
    try: p.stdin.close()
    except BrokenPipeError: pass
    sys.exit(p.wait())
def final(P,base,replace):
    full,share=Path(base+'.mp4'),Path(base+' - share.mp4')
    if (full.exists() or share.exists()) and not replace: sys.exit(f'{full.name} is already there. Use a new name (v2), or add --replace')
    if lint(P.layers(),P.T,P.ns.get('EDGE')): print('(rendering anyway)')
    cuts=[round(a*FPS) for a,_ in P.T.values()]; e=sorted({0,P.n,*(min(cuts,key=lambda c:abs(c-P.n*k/CORES)) for k in range(1,CORES))})
    ps=[subprocess.Popen([sys.executable,'-I',__file__,'_part',str(P.d),str(a),str(b),str(P.d/f'seg/_{a}.mp4')]) for a,b in zip(e,e[1:])]
    if any([p.wait() for p in ps]): sys.exit('render failed')
    (P.d/'seg/parts.txt').write_text(''.join(f"file '_{a}.mp4'\n" for a in e[:-1]))
    ff('-f','concat','-safe','0','-i',P.d/'seg/parts.txt','-i',P.d/'seg/cut.mov','-map','0:v','-map','1:a','-c:v','copy','-af',f'afade=t=out:st={P.total-.8}:d=0.8','-c:a','aac','-b:a','256k','-t',P.total,'-movflags','+faststart',full)
    m=min(12,3080/P.total)                                       # long videos: keep the share file under 400 MiB
    ff('-i',full,'-c:v','libx264','-preset','veryfast' if m==12 else 'medium','-crf','20','-maxrate',f'{m:.2f}M','-bufsize',f'{2*m:.2f}M',*TAG,'-c:a','copy','-movflags','+faststart',share)
    import numpy as np
    def pcm(f): return np.frombuffer(run('ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-').stdout,'<i2').astype(float)
    ok=True; ref=pcm(P.d/'seg/cut.mov')
    for f in (full,share):
        dec=run('ffmpeg','-v','error','-i',f,'-f','null','-',text=True).stderr.strip()
        n=int(run('ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f,text=True).stdout.strip().strip(','))
        a=pcm(f); m=min(len(a),len(ref))-16000; x,y=a[:m],ref[:m]; z=1<<(2*m).bit_length()
        if y.std()<1: lag,c=0,1.0             # silent video
        else: r=np.fft.irfft(np.fft.rfft(x,z)*np.conj(np.fft.rfft(y,z)),z); lag=int(r.argmax()); lag=lag-z if lag>z//2 else lag; c=np.corrcoef(x,y)[0,1]
        good=not dec and n==P.n and abs(lag)<160 and c>.98; ok&=good
        print('PASS' if good else 'FAIL',f.name,f'{f.stat().st_size/1e6:.0f} MB, {n}/{P.n} frames, sound {lag/16:.1f} ms off, match {c:.3f}',dec[-200:])
    ff('-i',share,'-vf',f'fps=1.2,scale=384:-2,tile=6x{math.ceil(P.total*1.2/6)}','-frames:v','1',P.d/'chk/final.jpg'); print(P.d/'chk/final.jpg'); sys.exit(not ok)

# ---------- getting to know the clips ----------
def look(P):
    from PIL import Image,ImageDraw
    fs=sorted(f for f in (P.d/'src').iterdir() if f.suffix.lower() in VID)
    def one(f):
        i=info(f)
        if not i or not i['dur']: return f,None,None
        if i['audio']: ff('-i',f,'-map',f"0:a:{i['track']}",'-ac','1','-ar','16000',P.d/f'txt/{f.stem}.wav')
        tall=i['h']>i['w']; n=16 if tall else 8; w=150 if tall else 300; o=P.d/f'chk/_{f.stem}.jpg'
        ff(*(['-skip_frame','nokey'] if i['dur']>8 else []),'-i',f,'-vf',f"fps={n/i['dur']:.6f},{tonemap(i['trc'])}scale={w}:-2,tile={n}x1",'-frames:v','1',o); return f,i,o
    with ThreadPoolExecutor(CORES) as ex: R=list(ex.map(one,fs))
    ims=[]
    for f,i,o in R:
        if not i: print(f'{f.name}: CANNOT READ (download it again?)'); continue
        print(f"{f.name:28s}{i['dur']:7.1f}s {i['w']}x{i['h']} {'HDR ' if tonemap(i['trc']) else ''}{'' if i['audio'] else 'NO SOUND'}")
        im=Image.open(o).convert('RGB'); s=Image.new('RGB',(2400,im.height+34),(20,20,20)); s.paste(im,(0,34)); step=i['dur']/(16 if i['h']>i['w'] else 8)
        ImageDraw.Draw(s).text((6,4),f"{f.name}   {i['dur']:.1f}s   one picture every {step:.1f}s",fill='yellow',font_size=24); ims.append(s); o.unlink()
    page,h,k=[],0,0
    for s in ims+[None]:
        if s is None or h+s.height>2300:
            if page:
                c=Image.new('RGB',(2400,h)); y=0
                for z in page: c.paste(z,(0,y)); y+=z.height
                c.save(P.d/f'chk/clips{k}.jpg',quality=85); print(P.d/f'chk/clips{k}.jpg'); k+=1; page,h=[],0
        if s is not None: page.append(s); h+=s.height
    other=[f.name for f in (P.d/'src').iterdir() if f.suffix.lower() not in VID]
    if other: print('photos and other files:',*other)
def near(P,spans):
    from PIL import Image,ImageDraw
    def one(a):
        f,s0,s1=a[1].rsplit(':',2); s0,s1=float(s0),float(s1); p=P.d/'src'/f; i=info(p) if p.exists() else None
        if not i: sys.exit(f'cannot read {f}')
        o=P.d/f'chk/_near{a[0]}.jpg'; ff('-ss',s0,'-t',s1-s0,'-i',p,'-vf',f"fps={10/(s1-s0):.6f},{tonemap(i['trc'])}scale=-2:{400 if i['h']>i['w'] else 270},tile=5x2",'-frames:v','1',o)
        im=Image.open(o).convert('RGB'); s=Image.new('RGB',(im.width,im.height+34),(20,20,20)); s.paste(im,(0,34)); ImageDraw.Draw(s).text((6,4),f'{a[1]}   one picture every {(s1-s0)/10:.2f}s',fill='yellow',font_size=24); o.unlink(); return s
    with ThreadPoolExecutor(CORES) as ex: ims=list(ex.map(one,enumerate(spans)))
    c=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims))); y=0
    for i in ims: c.paste(i,(0,y)); y+=i.height
    c.save(P.d/'chk/near.jpg',quality=85); print(P.d/'chk/near.jpg')
def hear(P,name,big,spans):
    import numpy as np
    from faster_whisper import WhisperModel
    m=WhisperModel('mobiuslabsgmbh/faster-whisper-large-v3-turbo' if big else 'Systran/faster-whisper-medium',device='cpu',compute_type='int8',cpu_threads=2)
    with open(P.d/f'txt/{name}.txt','w') as o:
        for a in spans:
            f,s0,s1=a.rsplit(':',2); s0,s1=float(s0),float(s1)
            if not (P.d/f'txt/{f}.wav').exists(): print(f'no sound file for {f} (run look, or cut for the rough cut)'); continue
            with wave.open(str(P.d/f'txt/{f}.wav')) as w: x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
            x=x[int(s0*16000):int(s1*16000)]
            if not len(x): print('nothing at',a); continue
            x=x*min(.9/max(abs(x).max(),1e-4),6); o.write(f'## {a}\n')
            for y in m.transcribe(x,language='ms',beam_size=3,condition_on_previous_text=False)[0]: o.write(f'{y.start+s0:7.2f}-{y.end+s0:7.2f} [{y.avg_logprob:.2f}] {y.text}\n')
            o.flush()
    print((P.d/f'txt/{name}.txt').read_text())

def main():
    a=sys.argv[1:]
    if len(a)<2 or a[0] not in ('new','look','hear','cut','check','final','_part'): sys.exit(__doc__)
    c,p,r=a[0],a[1],a[2:]
    if c=='new':
        d=Path(p)
        for x in ('src','seg','chk','txt'): (d/x).mkdir(parents=True,exist_ok=True)
        if (d/'project.py').exists(): sys.exit('project.py is already there, left as it is')
        shutil.copy(HERE/'project_example.py',d/'project.py'); print('put the clips in',d.resolve()/'src'); return
    P=Proj(p,need=c not in ('look','hear'))
    if c=='cut':
        gone=sorted({x for s in P.shots for x in [s[1]]+([P.aud[s[0]][0]] if s[0] in P.aud else []) if not (P.d/'src'/x).exists()})
        if gone: sys.exit('not in src/: '+', '.join(gone))
        odd=[x for x in r if x not in P.T]
        if odd: sys.exit('no shot called '+', '.join(odd))
    if c in ('check','final') and not (P.d/'seg/cut.mov').exists(): sys.exit('no rough cut yet: run "cut" first')
    if c=='look': near(P,r) if r else look(P)
    elif c=='hear': hear(P,r[0],'--big' in r,[x for x in r[1:] if x!='--big'])
    elif c=='cut': cut(P,r)
    elif c=='check': check(P,r)
    elif c=='_part': part(P,int(r[0]),int(r[1]),r[2])
    elif c=='final':
        b=[x for x in r if x!='--replace']
        if len(b)!=1: sys.exit('final needs one name, in quotes')
        final(P,b[0].removesuffix('.mp4'),'--replace' in r)
if __name__=='__main__': main()
