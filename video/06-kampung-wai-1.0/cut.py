D='./'
W,H,FPS=1920,1080,30
# video: (id,file,dur,xf,start,speed,box0,box1)  photo: (id,file,dur,xf,None,None,box0,box1)   box=(cx,cy,width) in source pixels; xf=blend into the shot, seconds
V0=(960,540,1920)
SHOTS=[
 ('hook','IMG_5898',4.2,0,25.0,.5,V0,(1060,560,1740)),
 ('title','IMG_5823',4.2,.6,None,None,(2016,1650,4032),(2016,1720,3420)),
 ('gerabak','IMG_5843',3.8,0,None,None,(1500,2050,2700),(2682,2120,2700)),
 ('geng','IMG_5847',3.0,0,None,None,(1512,1560,3024),(1512,1620,2900)),
 ('jalan','IMG_5833',2.6,0,None,None,(1850,1700,3500),(2230,1700,3500)),
 ('sawah','IMG_5863',4.0,.4,6.4,1,V0,(960,560,1760)),
 ('menung','IMG_5862',2.8,0,None,None,(1512,2500,2900),(1350,2560,2500)),
 ('senyum','IMG_5859',2.6,0,None,None,(1550,2130,2600),(1570,2080,2350)),
 ('bukit','IMG_5881',2.8,.4,1.5,.5,V0,(860,520,1700)),
 ('istana','IMG_5888',3.6,0,None,None,(1750,1560,3000),(1500,1560,1900)),
 ('terusan','IMG_5898',3.6,0,28.4,1,V0,(960,560,1800)),
 ('lubang','IMG_5908',4.0,0,None,None,(2016,1500,4032),(2150,1500,1700)),
 ('biru','IMG_5917',4.2,.4,None,None,(1700,731,2600),(1512,2080,3024)),
 ('selfie','IMG_5915',2.0,0,None,None,(1674,1980,2700),(1674,1960,2560)),
 ('kamera','IMG_5932',3.0,0,None,None,(1512,2450,3024),(1480,2480,2600)),
 ('peace','IMG_5927',2.6,0,None,None,(1600,1900,2800),(1640,1870,2560)),
 ('tamat','IMG_5898',5.2,.5,21.4,.5,V0,(860,580,1760)),
]
# original clip sound, natural speed; photos borrow the sound recorded at the same stop
AUD=[('hook','hook','IMG_5898',25.0),('title','gerabak','IMG_5879',.4),('geng','jalan','IMG_5880',1.0),('sawah','menung','IMG_5863',6.4),('senyum','senyum','IMG_5879',8.4),
 ('bukit','istana','IMG_5881',1.4),('terusan','terusan','IMG_5898',28.4),('lubang','biru','IMG_5898',2.0),('selfie','peace','IMG_5922',1.0),('tamat','tamat','IMG_5898',21.4)]
T={}; t=0
for s in SHOTS: T[s[0]]=(round(t,3),round(t+s[2],3)); t+=s[2]
TOTAL=round(t,3)
