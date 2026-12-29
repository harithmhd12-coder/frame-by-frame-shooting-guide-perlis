# sound under the map: the hum inside their own bus, nothing added. The last ride ends in the sound of the paddy field.
import subprocess,numpy as np,wave
P=__import__('os').environ.get('REPO','.')+'/video/20-memori-perlis-v8/src/'; R=48000
SEC=dict(hook=3.6,mula=4.8,sarapan=4.9,getah=4.1,tasik=4.3,kuala=4.9,wai=4.6,warna=4.3,sawah=4.3,jeti=4.1,pasar=4.6,jerai=5.0,tamat=8.6)
def rd(f,a,d): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(a),'-i',P+f,'-t',str(d),'-map','0:a:0','-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2).copy()
hum=rd('bas_low.mp4',0,12)
for i,(k,d) in enumerate(SEC.items()):
    n=round(d*R); m=n if k!='tamat' else round(3.6*R); o=(i*37%60)/10; x=hum[int(o*R):int(o*R)+m]; t=np.arange(m)/R; g=np.clip(t/.5,0,1)*np.clip((m/R-t)/.6,0,1); y=np.zeros((n,2),'f4'); y[:len(x)]=x*(g[:len(x)]*.55)[:,None]
    if k=='tamat':                 # only the quiet part of the field clip (nobody is talking there), three times with soft joins
        q=rd('vid8_IMG_5944.MOV',4.8,2.1); c=round(.5*R); u=np.linspace(0,1,c)[:,None]; q2=q.copy(); q2[:c]*=u**.5; q2[-c:]*=(1-u)**.5; h=len(q)-c; z=np.zeros((h*3+c,2),'f4')
        for j in range(3): z[j*h:j*h+len(q)]+=q2
        e=round(3.3*R); z=z[:n-e]; t=np.arange(len(z))/R; y[e:e+len(z)]+=z*(1.6*np.clip(t/.6,0,1)*np.clip((len(z)/R-t)/.9,0,1))[:,None]
    w=wave.open(P+f'peta_{k}.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close(); print(k,d,round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1))
