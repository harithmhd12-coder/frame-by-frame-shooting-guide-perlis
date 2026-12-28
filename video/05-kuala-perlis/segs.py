import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'.')
from cut import *
# HLG phone clips: container conversion to normal video only. No grade on anything.
HLG="zscale=tin=bt709:min=bt2020nc:pin=bt2020:rin=tv:t=bt709:m=bt709:p=bt709:r=tv,format=yuv420p,"
def go(k):
    n,f,a,d=SHOTS[k]; vf=(HLG if f.startswith('IMG') else '')+f'fps={FPS},setsar=1'
    r=subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',D+'src/'+f,'-map','0:v:0','-map','0:a:0','-t',str(d),'-vf',vf,
      '-af',f'aresample=48000,apad,atrim=0:{d},afade=t=in:d=0.03,afade=t=out:st={d-0.04}:d=0.04','-ac','2','-frames:v',str(round(d*FPS)),
      '-c:v','libx264','-preset','veryfast','-crf','12','-threads','2','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',
      '-c:a','pcm_s16le',D+f'seg/{k:02d}.mov'],capture_output=True,text=True)
    return n,r.returncode,r.stderr[-300:]
with ThreadPoolExecutor(3) as ex:
    for x in ex.map(go,range(len(SHOTS))):
        if x[1] or x[2]: print(x)
open(D+'seg/list.txt','w').write(''.join(f"file '{D}seg/{k:02d}.mov'\n" for k in range(len(SHOTS))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',D+'seg/list.txt','-c','copy',D+'seg/cut.mov'],check=True)
print(TOTAL,T)
