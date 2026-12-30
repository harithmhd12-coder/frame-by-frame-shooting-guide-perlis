# the rides of the nature teaser:  REPO=... PETA_KERJA=... GAMBAR=gambar_n python peta_n.py <leg> out.mp4 | still.jpg t [t ...]
# same map and bus as ../../23-teaser-video-travel/peta/peta_t.py, other places, light and lengths
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.environ.get('PETA_T',H+'/../../23-teaser-video-travel/peta'),H+'/../../22-memori-perlis-v10/peta']
import peta_t as p
b=lambda n0,n: (round((n0+n)*60/132*30)-round(n0*60/132*30))/30      # beats of the song
p.LEG={'hook':(None,'day','day',b(0,10)),'tasik':('hook','day','day',b(18,8)),'kuala':('tasik','day','gold',b(38,8)),'sawah':('kuala','gold','day',b(58,8)),'jerai':('sawah','day','dawn',b(78,8)),'tamat':('jerai','day','night',b(114,19))}
p.ORDER=['hook','getah','tasik','kuala','wai','sawah','jerai']      # only places we have a nature picture of
if __name__=='__main__':
    if sys.argv[1]=='panjang': print({k:v[3] for k,v in p.LEG.items()}); sys.exit()
    L=p.Leg(sys.argv[1]); out=sys.argv[2]
    if out.endswith('.jpg'):
        F=[p.cv2.resize(L.frame(round(float(t)*p.FPS)),(960,540),interpolation=p.cv2.INTER_AREA) for t in sys.argv[3:]]; F+=[F[0]*0]*(-len(F)%3); p.cv2.imwrite(out,p.np.vstack([p.np.hstack(F[i:i+3]) for i in range(0,len(F),3)])); sys.exit()
    f=p.subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 10 -threads 2 -color_primaries bt709 -color_trc bt709 -colorspace bt709'.split()+[out],stdin=p.subprocess.PIPE)
    for i in range(L.n): f.stdin.write(L.frame(i).tobytes())
    f.stdin.close(); sys.exit(f.wait())
