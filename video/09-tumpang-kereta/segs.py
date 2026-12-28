import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'.')
from cut import *
from PIL import Image
# HDR phone clips -> normal video, matched to the phone's own photos. No grade on anything.
HLG="zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=150,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
def go(k):
    s=SHOTS[k]; n,f,a,d=s[:4]
    if a is None:
        cx,cy,w=s[4]; h=w*9/16; im=Image.open(D+'pic/'+f); x=min(max(cx-w/2,0),im.width-w); y=min(max(cy-h/2,0),im.height-h)
        im.resize((W,H),Image.LANCZOS,box=(x,y,x+w,y+h)).save(D+f'seg/{n}.png')
        inp=['-loop','1','-framerate','30','-i',D+f'seg/{n}.png','-ss',str(s[5][1]),'-i',D+'src/'+s[5][0]]; m='1:a:0'; vf='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,'
    else: inp=['-ss',str(a),'-i',D+'src/'+f]; m='0:a:0'; vf=(HLG if f.startswith('IMG') else '')+('transpose=1,' if f=='IMG_5972.MOV' else '')+('crop=%d:%d:%d:%d,scale=1920:1080:flags=lanczos,'%(s[4][2],s[4][3],s[4][0],s[4][1]) if len(s)>4 else '')
    if n in AUD: inp+=['-ss',str(AUD[n][1]),'-i',D+'src/'+AUD[n][0]]; m='1:a:0'
    r=subprocess.run(['ffmpeg','-v','error','-y',*inp,'-map','0:v:0','-map',m,'-t',str(d),'-vf',vf+f'fps={FPS},setsar=1',
      '-af',f'aresample=48000,apad,atrim=0:{d},afade=t=in:d=0.03,afade=t=out:st={d-0.04}:d=0.04','-ac','2','-frames:v',str(round(d*FPS)),
      '-c:v','libx264','-preset','veryfast','-crf','12','-threads','2','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-video_track_timescale','30000',
      '-c:a','pcm_s16le',D+f'seg/{k:02d}.mov'],capture_output=True,text=True)
    return n,r.returncode,r.stderr[-300:]
ks=[int(v) for v in sys.argv[1:]] or range(len(SHOTS))
with ThreadPoolExecutor(4) as ex:
    for x in ex.map(go,ks):
        if x[1] or x[2]: print(x)
open(D+'seg/list.txt','w').write(''.join(f"file '{D}seg/{k:02d}.mov'\n" for k in range(len(SHOTS))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',D+'seg/list.txt','-c','copy',D+'seg/cut.mov'],check=True)
print(TOTAL,T)
