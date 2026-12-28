D='./'
W,H,FPS=1920,1080,30
# clip: (id,file,start,dur)   photo: (id,file,None,dur,(crop centre x,centre y,width),(sound file,start))
SHOTS=[
 ('wall','IMG_5944.MOV',0.5,4.4),
 ('perlis','IMG_6008.MOV',3.6,2.8),
 ('hai','IMG_5972.MOV',3.35,2.0,(0,745,1080,608)),
 ('jalan','v241.mp4',2.2,4.0),
 ('penat','v241.mp4',40.2,2.6,(320,215,960,540)),
 ('lalu','v418.mp4',20.0,5.6),
 ('bye','v381.mp4',10.6,3.0),
 ('cuba','v503.mp4',6.5,3.2),
 ('nego','v503.mp4',12.4,2.4),
 ('naik','v503.mp4',17.3,2.3),
 ('gerak','v503.mp4',21.0,1.9),
 ('driver','v526.mp4',2.6,4.6),
 ('kiri','v083.mp4',6.5,1.6),
 ('kanan','v100.mp4',7.6,1.6),
 ('depan','v526.mp4',25.2,2.4),
 ('pokok','v567.mp4',2.6,3.0),
 ('sampai','v567.mp4',32.8,2.6),
 ('tunggu','IMG_5951.MOV',4.6,3.2,(0,850,1080,608)),
 ('lambat','IMG_5947.MOV',16.2,2.6,(0,770,1080,608)),
 ('berdua','v044.mp4',12.0,5.0),
 ('esok','v044.mp4',20.0,3.6,(280,215,960,540)),
 ('tamat','IMG_5972.MOV',7.0,2.2,(0,745,1080,608)),
]
# picture stays, sound comes from a quieter moment of the same clip
AUD={'jalan':('v241.mp4',48.0),'berdua':('v044.mp4',17.4)}
T={}; t=0
for s in SHOTS: T[s[0]]=(round(t,3),round(t+s[3],3)); t+=s[3]
TOTAL=round(t,3)
