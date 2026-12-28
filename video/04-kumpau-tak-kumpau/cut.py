# shot list shared by segment render + overlay render
D='./'
W,H,FPS=1920,1080,30
SHOTS=[
 ('hook','t038.mp4',51.2,2.8),
 ('cat','t038.mp4',0.1,2.0),
 ('pro','t038.mp4',19.0,2.6),
 ('misi','t038.mp4',33.9,3.4),
 ('target','t038.mp4',39.8,2.8),
 ('sorok','t038.mp4',43.8,2.3),
 ('mesy','t108.mp4',0.4,2.6),
 ('kepala','t108.mp4',12.5,2.5),
 ('tali','t108.mp4',44.5,2.5),
 ('geng','t162.mp4',62.0,2.6),
 ('sana','t162.mp4',68.7,2.8),
 ('baby','IMG_5777.MOV',6.8,2.4),
 ('tido','IMG_5776.MOV',3.0,2.6),
 ('tiba','IMG_5778.MOV',0.3,2.5),
 ('ikan','IMG_5782.MOV',3.0,3.4),
 ('sign','IMG_5778.MOV',5.0,2.8),
 ('coklat','IMG_5783.MOV',5.6,2.9),
 ('skor','t082.mp4',3.2,4.8),
]
T={}; t=0
for n,f,a,d in SHOTS: T[n]=(round(t,3),round(t+d,3)); t+=d
TOTAL=round(t,3)
