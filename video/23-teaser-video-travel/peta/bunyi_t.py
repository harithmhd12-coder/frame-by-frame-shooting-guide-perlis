# sound under the map: the hum inside their own bus, nothing added.
import subprocess,numpy as np,wave
P=__import__('os').environ.get('REPO','.')+'/video/20-memori-perlis-v8/src/'; R=48000
SEC=dict(hook=5.0,mula=4.5,tasik=4.0,kuala=4.5,wai=4.0,tamat=9.0)
def rd(f,a,d): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(a),'-i',P+f,'-t',str(d),'-map','0:a:0','-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2).copy()
hum=rd('bas_low.mp4',0,12)
for i,(k,d) in enumerate(SEC.items()):
    n=round(d*R); m=n; o=(i*37%60)/10; x=hum[int(o*R):int(o*R)+m]; t=np.arange(m)/R; g=np.clip(t/.5,0,1)*np.clip((m/R-t)/.6,0,1); y=np.zeros((n,2),'f4'); y[:len(x)]=x*(g[:len(x)]*.55)[:,None]
    w=wave.open(P+f'tz_{k}.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close(); print(k,d,round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1))
