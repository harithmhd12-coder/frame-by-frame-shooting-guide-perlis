D='./'
W,H,FPS=1920,1080,30
SHOTS=[
 ('hook','v392.mp4',17.5,2.6),
 ('plan','v504.mp4',0.0,3.7),
 ('welcome','v424.mp4',19.95,6.9),
 ('batu','v424.mp4',8.6,2.5),
 ('suspek','v424.mp4',40.95,2.0),
 ('panjat','v392.mp4',7.4,3.0),
 ('surut','v304.mp4',1.6,5.4),
 ('jalan','IMG_5810.MOV',1.0,2.6),
 ('lopak','v496.mp4',0.2,2.6),
 ('planb','v424.mp4',32.9,2.4),
 ('siluet','v424.mp4',36.7,3.3),
 ('makan','v358.mp4',16.0,2.6),
 ('vibes','v358.mp4',39.5,2.5),
 ('sunset','v392.mp4',30.6,3.4),
 ('skor','v468.mp4',3.0,4.8),
]
T={}; t=0
for n,f,a,d in SHOTS: T[n]=(round(t,3),round(t+d,3)); t+=d
TOTAL=round(t,3)
