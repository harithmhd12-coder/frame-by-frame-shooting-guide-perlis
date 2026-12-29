# signs for v9: Nurmz Selera Kampung beside the blue roof, Tasik Timah Tasoh moved to its lake, the old Sarapan sign gone
import cv2,numpy as np; from PIL import Image,ImageDraw,ImageFont
S=__import__('os').environ.get('PETA_KERJA','kerja')+'/'; FT=__import__('os').environ.get('REPO','.')+'/fonts/Gloock-Regular.ttf'
src=cv2.imread(S+'peta_v8.png'); im=src.astype('f4').copy(); G=lambda a: int(round(a/.75))      # G: numbers read off a 0.75 crop that starts at (3800,1200)
OX,OY=4320,1810                                                                                 # plaque of the old Tasik sign: x 88-786, y 41-177 from here
def red(p): b,g,r=[p[...,i].astype(int) for i in range(3)]; return ((r>120)&(r-g>55)&(r-b>55))|((r>70)&(r-g>45)&(g<60))
sx,sy=3800+G(1408),1200+G(584)                                                                  # plaque of the Sarapan sign
sw=G(1668)-G(1408)
# sprite of the whole Tasik sign (its right end comes from the Sarapan sign, the old one is behind the roof)
L=src[OY+30:OY+190,OX+20:OX+740].copy(); top=[int(np.argmax(np.abs(np.diff(src[a-20:a+30,b].astype(int).sum(1))))) -20+a for a,b in ((OY+42,OX+400),(sy,sx+150))]
R0=sx+sw-46; R=src[top[1]-(top[0]-(OY+30)):,:][:160,R0:R0+46+70].copy(); W=740-20+R.shape[1]; sp=np.hstack([L,R]); print('tops',top,sp.shape)
m=np.zeros(sp.shape[:2],'u1'); a=top[0]-(OY+30)+1; m[a:a+134,69:L.shape[1]+46]=1; rr=red(sp); rr[:,69:L.shape[1]+44]=False; rr[:a+12]=False; rr[a+134:]=False; m|=cv2.morphologyEx(rr.astype('u1'),cv2.MORPH_CLOSE,np.ones((5,5),'u1')); al=cv2.GaussianBlur(m.astype('f4'),(0,0),.8)
# 1. Sarapan sign -> grass
q=im[1800:2400,5250:6350]; o=q.copy(); g=src[1200+G(602):1200+G(602)+165,3800+G(476):3800+G(476)+520].astype('f4'); g=np.hstack([g,g[:,::-1]]); g=np.vstack([g[::-1],g])[70:270,:640]      # 5250,1800: the view the numbers below are read from
def poly(P,f): m=np.zeros(q.shape[:2],'u1'); cv2.fillPoly(m,[np.array(P)],255); return cv2.GaussianBlur(m.astype('f4')/255,(0,0),f)[...,None]
lit=o[335:352,500:800].mean((0,1)); g+=lit-g.mean((0,1)); full=o.copy(); full[166:366,300:940]=g
k=np.maximum(poly([(306,178),(480,172),(700,136),(868,181),(916,203),(920,232),(892,290),(856,322),(490,350),(482,374),(306,374)],4),0); q[:]=o*(1-k)+full*k
R=o[215:300,328:352].mean((0,1))/lit; h=poly([(300,190),(468,184),(474,374),(300,374)],2.2)*k; q[:]=q*(1-h)+q*R*h
roof=np.zeros(q.shape[:2],'u1'); cv2.fillPoly(roof,[np.array([(0,160),(309,163),(320,399),(0,400)])],1); cv2.ellipse(roof,(390,404),(59,44),0,0,360,1,-1); r_=cv2.GaussianBlur(roof.astype('f4'),(0,0),.7)[...,None]; q[:]=q*(1-r_)+o*r_
# 2. new words on the old plaque
p=im[OY:OY+260,OX:OX+900]; t0,t1=66,142; u=np.linspace(0,1,t1-t0)[:,None,None]; A=cv2.GaussianBlur(p[t0-6:t0,120:760].mean(0,keepdims=True),(41,1),0); B=cv2.GaussianBlur(p[t1:t1+6,120:760].mean(0,keepdims=True),(41,1),0); p[t0:t1,120:760]=A*(1-u)+B*u+np.random.default_rng(1).normal(0,1.1,(t1-t0,640,1))
f=ImageFont.truetype(FT,300); b=f.getbbox('Nurmz Selera Kampung'); cap=f.getbbox('T'); sc=min(50/(cap[3]-cap[1]),648/(b[2]-b[0])); print('scale vs old',sc/(50/(cap[3]-cap[1])))
t=Image.new('L',(b[2]-b[0]+80,520),0); ImageDraw.Draw(t).text((40-b[0],60-cap[1]),'Nurmz Selera Kampung',font=f,fill=255); t=cv2.resize(np.array(t),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA).astype('f4')/255
ch=(cap[3]-cap[1])*sc; X=round(437-t.shape[1]/2); Y=round(105-ch/2-60*sc); M=np.zeros(p.shape[:2],'f4'); M[Y:Y+t.shape[0],X:X+t.shape[1]]=t
side=M.copy()
for d in range(1,6): side=np.maximum(side,np.roll(M,(-round(d*.35),d),(0,1)))
p[:]=p*(1-side[...,None]*.62)+side[...,None]*.62*np.array([88,98,104],'f4'); p[:]=p*(1-M[...,None])+M[...,None]*np.array([40,54,88],'f4')
# 3. the Tasik sign on the shore of the lake
cx,cy=3800+G(228),1200+G(238); X,Y=cx-sp.shape[1]//2,cy-a-67; H_,W_=sp.shape[:2]; pad=60; q=im[Y-pad:Y+H_+pad,X-pad:X+W_+pad]; sh=np.zeros(q.shape[:2],'f4'); sh[pad+8:pad+8+H_,pad+16:pad+16+W_]=m; sh=cv2.GaussianBlur(sh,(0,0),7)[...,None]*.5; q*=1-sh
q=im[Y:Y+H_,X:X+W_]; q[:]=q*(1-al[...,None])+sp*al[...,None]
out=im.clip(0,255).round().astype('u1'); cv2.imwrite(S+'peta.png',out); d=np.abs(out.astype(int)-src).max(2)>2; n,_,st,_=cv2.connectedComponentsWithStats(cv2.dilate(d.astype('u1'),np.ones((41,41)))); np.save(S+'ubah.npy',st[1:]); print(st[1:])
cv2.imwrite(S+'lihat.jpg',cv2.resize(out[1200:2500,3500:6400],None,fx=.66,fy=.66,interpolation=cv2.INTER_AREA))
