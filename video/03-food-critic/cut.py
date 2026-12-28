# shot list shared by segment render + overlay render
D='./'
W,H,FPS=1920,1080,30
SHOTS=[
 ('hook','d004.mp4',6.0,2.4),
 ('tease','d004.mp4',22.3,2.2),
 ('bas','c995.mp4',5.4,3.7),
 ('nasi','a959.mp4',0.2,2.6),
 ('konon','a959.mp4',5.6,2.0),
 ('sikit','a959.mp4',11.8,1.6),
 ('apam','a959.mp4',15.7,2.6),
 ('senyap','b982.mp4',0.2,2.2),
 ('slurp','b982.mp4',5.8,3.0),
 ('kerja','d004.mp4',9.5,2.6),
 ('periksa','d004.mp4',17.2,3.0),
 ('reject','d004.mp4',29.0,3.6),
 ('kedua','d004.mp4',39.0,2.3),
 ('hmm','d004.mp4',41.6,1.8),
 ('sedap','d004.mp4',43.5,2.8),
 ('rating','d004.mp4',2.4,3.6),
]
T={}; t=0
for n,f,a,d in SHOTS: T[n]=(round(t,3),round(t+d,3)); t+=d
TOTAL=round(t,3)
