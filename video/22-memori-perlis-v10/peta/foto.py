# first picture of every place (the camera flies into it) and last picture (the camera pulls out of it)
import subprocess,sys,cv2,numpy as np; from concurrent.futures import ThreadPoolExecutor
P=__import__('os').environ.get('REPO','.')+'/video/21-memori-perlis-v9/'; O=__import__('os').environ.get('PETA_KERJA','kerja')+'/gambar/'
ns=dict(WHT=1,YEL=2); import os; os.chdir(P); exec(open('project.py').read(),ns); S=ns['SHOTS']; J=[]
for i,s in enumerate(S):
    if s[0].startswith('peta_'):
        k=s[0][5:]
        if i+1<len(S): J.append((k,S[i+1][0],0))
        if i: J.append((S_prev,S[i-1][0],round(S[i-1][3]*30)-1))
        S_prev=k
def g(j):
    k,n,f=j; o=O+k+('_z' if f else '')+'.png'; r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',f'{max(0,f/30-.001)}','-i',f'{P}seg/{n}.mov','-frames:v','1',o],capture_output=True,text=True); return f'{k} {n} {f} {r.stderr[-90:]}'
with ThreadPoolExecutor(3) as ex: print(*ex.map(g,J),sep='\n')
im=cv2.imread(P+'src/sawah.jpg'); print(im.shape)
ks=[j[0] for j in J if not j[2]]; T=[]
for k in ks:
    r=[]
    for z in ('','_z'): q=cv2.imread(O+k+z+'.png'); q=np.zeros((270,480,3),'u1') if q is None else cv2.resize(q,(480,270),interpolation=cv2.INTER_AREA); cv2.putText(q,k+z,(8,24),0,.8,(0,255,255),2); r.append(q)
    T.append(np.hstack(r))
cv2.imwrite(O+'semua.jpg',np.vstack([np.hstack(T[i:i+2]) for i in range(0,len(T),2)]))
