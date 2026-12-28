import subprocess,sys
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'.')
from cut import *
from PIL import Image
# HDR phone clips -> normal video, tone mapped like the phone does for its own photos. No grade on anything.
HLG="zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=150,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv444p"
C=['-c:v','libx264','-preset','veryfast','-crf','12','-threads','2','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv']
RAW='scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p'
def ease(p): return p*.75+(p*p*(3-2*p))*.25
def go(k):
    n,f,d,x,a,sp,b0,b1=SHOTS[k]; N=round((d+x)*FPS); out=D+f'seg/{k:02d}.mov'
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf',RAW,*C,out],stdin=subprocess.PIPE)
    if a is None: src=Image.open(D+f'pic/{f}.png'); src.load()
    else:
        dec=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a-x*sp:.4f}','-i',D+f'src/{f}.MOV','-an','-vf',f'setpts=(PTS-STARTPTS)/{sp},fps=30,'+HLG+',scale=in_color_matrix=bt709,format=rgb24','-frames:v',str(N),'-f','rawvideo','-'],stdout=subprocess.PIPE)
    got=0
    for i in range(N):
        if a is not None:
            r=dec.stdout.read(W*H*3)
            if len(r)<W*H*3: break
            src=Image.frombytes('RGB',(W,H),r)
        p=ease(i/(N-1)); cx,cy,w=(u+(v-u)*p for u,v in zip(b0,b1)); h=w*9/16
        x0=min(max(cx-w/2,0),src.width-w); y0=min(max(cy-h/2,0),src.height-h)
        enc.stdin.write(src.resize((W,H),Image.LANCZOS if a is None else Image.BICUBIC,box=(x0,y0,x0+w,y0+h)).tobytes()); got+=1
    enc.stdin.close(); enc.wait(); return n,got,N
if __name__=='__main__':
    ks=[int(v) for v in sys.argv[1:]] or range(len(SHOTS))
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(go,ks):
            if r[1]!=r[2]: print('SHORT',r)
    inp=[]; fc=[]; 
    for k in range(len(SHOTS)): inp+=['-i',D+f'seg/{k:02d}.mov']; fc.append(f'[{k}:v]settb=AVTB,fps=30[v{k}]')
    # runs of hard cuts are joined first, then blended together
    cur='v0'
    for k in range(1,len(SHOTS)):
        x=SHOTS[k][3]
        if x: fc.append(f"[{cur}][v{k}]xfade=transition={'fadeblack' if SHOTS[k][0]=='title' else 'fade'}:duration={x}:offset={T[SHOTS[k][0]][0]-x:.4f}[j{k}]")
        else: fc.append(f'[{cur}][v{k}]concat=n=2:v=1:a=0,settb=AVTB,fps=30[j{k}]')
        cur=f'j{k}'
    m=len(SHOTS); mix=[]; XF=.35
    for q,(s,e,f,a) in enumerate(AUD):
        inp+=['-i',D+f'src/{f}.MOV']; t0=T[s][0]; t1=T[e][1]; hd=min(XF,a) if q else 0; tl=XF if q<len(AUD)-1 else 0
        fc.append(f"[{m+q}:a:0]aresample=48000,aformat=channel_layouts=stereo,atrim={a-hd}:{a+t1-t0},asetpts=PTS-STARTPTS,afade=t=in:d={hd or .05}:curve=qsin,afade=t=out:st={t1-t0+hd-XF}:d={XF}:curve=qsin,adelay={round((t0-hd)*1000)}:all=1[a{q}]"); mix.append(f'[a{q}]')
    fc.append(''.join(mix)+f'amix=inputs={len(AUD)}:normalize=0:duration=longest,apad,atrim=0:{TOTAL}[a]')
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map',f'[{cur}]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','pcm_s16le','-frames:v',str(round(TOTAL*FPS)),D+'seg/cut.mov'],check=True)
    print(TOTAL,T)
