# shot list shared by segment render + overlay render
D='./'
W,H,FPS=1920,1080,30
SHOTS=[ # id, file, start, dur
 ('hook','IMG_5711.MOV',17.4,2.8),
 ('tease','temp_584336.mp4',36.1,1.4),
 ('drip','temp_676458.mp4',5.5,2.2),
 ('walk','IMG_5708.MOV',2.0,4.5),
 ('pakcik','temp_685969.mp4',2.6,3.3),
 ('demo','temp_685969.mp4',19.6,3.0),
 ('sekali','temp_685969.mp4',27.0,4.0),
 ('s1','IMG_5711.MOV',1.0,2.0),
 ('s2','IMG_5711.MOV',9.0,2.0),
 ('s3','IMG_5711.MOV',20.3,2.6),
 ('tanya','temp_584336.mp4',13.7,3.9),
 ('hulur','temp_584336.mp4',31.6,2.3),
 ('fokus','temp_584336.mp4',41.0,2.6),
 ('baik','temp_584336.mp4',62.9,2.1),
 ('nipis','temp_584336.mp4',69.3,2.9),
 ('bantu','temp_584336.mp4',76.2,2.4),
 ('jadi','temp_584336.mp4',91.4,2.5),
 ('titik','temp_676458.mp4',7.6,2.4),
 ('tumbuh','temp_584336.mp4',112.9,3.3),
 ('akhir','IMG_5708.MOV',8.4,5.1),
]
T={}; t=0
for n,f,a,d in SHOTS: T[n]=(round(t,3),round(t+d,3)); t+=d
TOTAL=round(t,3)
