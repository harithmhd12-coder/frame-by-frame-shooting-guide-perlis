D='dji_export_20261226_125357_1798261051291_editor.mp4'
EDGE=(160,95)
def P(y): return (0,y,2160,1215)       # tall 4K clip: full-width 16:9 window starting at row y
def H(y): return (0,y,1080,608)
G,F,K,L,R,W='old_perlis.mov','old_vid3.mov','old_vid4.mov','old_vid5.mov','old_vid8.mov','old_vid9.mov'   # clean cuts of the earlier videos
SHOTS=[
 ('hook','IMG_1624.MOV',0.0,2.8),
 ('tajuk','IMG_1393.MOV',0.6,3.2,P(1050)),
 ('bukit','IMG_1363.MOV',8.4,2.4,P(1100)),
 ('tasik','IMG_1404.MOV',12.6,2.4,P(1050)),
 ('payung','IMG_1363.MOV',2.0,2.4,P(620)),
 ('pose','IMG_1384.MOV',0.2,2.8,P(1650)),
 ('g1','g1.jpg',None,0.7,(960,1650,1920)),
 ('g2','g2.jpg',None,0.7,(540,420,1080)),
 ('g3','g3.jpg',None,0.7,(960,1500,1920)),
 ('g4','g4.jpg',None,1.5,(1280,720,2560)),
 ('sawah',W,4.5,2.5),
 ('jalan',R,0.0,4.4),
 ('getah',G,6.6,2.4),
 ('susu',G,0.0,2.2),
 ('pancing',K,0.1,2.4),
 ('ikanmana',K,28.95,2.2),
 ('ikan',K,36.6,2.4),
 ('makan',F,14.6,2.4),
 ('reject',F,28.4,3.0),
 ('sedap',F,35.7,2.4),
 ('mana',L,6.35,6.8),
 ('laut',L,23.3,2.7),
 ('sunset',L,42.1,2.7),
 ('kampung','IMG_8539.MOV',1.6,2.4,P(1200)),
 ('rumah','rumah.jpg',None,0.8,(2142,2450,4284)),
 ('tangga','tangga.jpg',None,0.8,(2142,2900,4284)),
 ('laman','laman.jpg',None,1.0,(2142,2300,4284)),
 ('putra','putra.jpg',None,1.6,(2142,1250,4284)),
 ('sungai','sungai.jpg',None,2.6,(2142,3000,4284)),
 ('konvoi','konvoi2.jpg',None,2.6,(1280,900,2560)),
 ('lambai','IMG_8490.MOV',5.2,4.2,P(1100)),
 ('wai','lv_0_20261226184401.mp4',3.7,4.8,H(440)),
 ('best','IMG_1417.MOV',9.2,3.9),
 ('tunggu',D,1.0,2.4),
 ('baby',D,20.0,2.2),
 ('bot','video_20261226_131114.mp4',2.0,2.4,H(620)),
 ('batu','IMG_1617.MOV',1.6,4.8,P(1500)),
 ('laju1','IMG_1619.MOV',0.0,2.2),
 ('laju3','IMG_1624.MOV',30.6,3.4),
 ('laju4','IMG_1675.MOV',45.0,2.6),
 ('malam','IMG_8618.MOV',5.0,2.6,P(1300)),
 ('geng','sawah.jpg',None,2.6,(2048,1152,4096)),
 ('tamat','IMG_1475.MOV',2.4,4.6,P(1500)),
]
AUD={'wai':('wa27_002035.mp4',3.96),'g1':('IMG_1363.MOV',3.0),'g2':('IMG_1363.MOV',3.7),'g3':('IMG_1363.MOV',4.4),'g4':('IMG_1363.MOV',5.1),
 'konvoi':('IMG_8491.MOV',0.5),'geng':('IMG_8490.MOV',14.0),'rumah':('IMG_8539.MOV',4.0),'tangga':('IMG_8539.MOV',4.8),'laman':('IMG_8539.MOV',5.6),
 'putra':('IMG_8542.MOV',0.5),'sungai':('IMG_8542.MOV',5.0)}
TURN={}
def captions(T):
    def no(n,ask,x,y,s1,x2,y2,s2,no='TAK ADA.',d=.75,end=None):      # the running joke: a question, then the flat answer
        a,b=T[n]; b=end or b; tx(ask,x,y,s1,a+.1,b); return tx(no,x2,y2,s2,a+d,b,col=YEL)
    a,b=T['hook'];  tx('Perlis?',170,100,130,a+.05,b); tx('TAK ADA',170,235,140,a+.45,b,col=YEL); tx('APA PUN.',170,365,140,a+.85,b,col=YEL)
    a,b=T['tajuk']; tx('PERLIS TAK ADA APA',210,110,175,a+.1,b,col=YEL); tx('jom tengok BETUL ke tak',480,785,130,a+1.1,b)
    no('bukit','Bukit?',170,110,170,170,770,230)
    no('tasik','Tasik?',170,110,170,170,770,230)
    no('payung','Langit biru?',170,110,150,170,280,220)
    no('pose','Tempat bergambar?',170,110,140,1190,420,155)
    a,b=T['g1'][0],T['g3'][1]; tx('KLIK! KLIK! KLIK!',540,790,190,a+.05,b,col=YEL)
    a,b=T['g4']; tx('SEMUA nak pose',600,110,150,a+.05,b)
    no('sawah','Sawah?',170,110,170,170,770,230)
    a,b=T['jalan']; tx('Kereta lalu?',1240,110,115,a+.1,a+2.6); tx('TAK ADA.',1240,245,145,a+.75,a+2.6,col=YEL); q('"Boleh pulak ADA KERETA LALU"',200,110,130,a+2.65,b); emo('\U0001F923',900,770,170,a+3.3,b)
    no('getah','Pokok getah?',170,110,150,170,270,210)
    a,b=T['susu']; tx('Susu?',170,110,170,a+.1,b); tx('ni GETAH lah',170,780,190,a+.7,b,col=YEL)
    no('pancing','Ikan?',560,800,170,980,790,190)
    a,b=T['ikanmana']; tx('"ikan MANA?"',170,830,130,a+.1,b); emo('\U0001F923',1550,770,170,a+.8,b)
    a,b=T['ikan']; tx('eh.',170,110,170,a+.05,b); tx('ADA rupanya!!',560,725,220,a+.6,b,col=YEL)
    no('makan','Makanan sedap?',170,820,130,1130,800,170)
    a,b=T['reject']; tx('REJECT!!',1140,600,190,a+.7,b,col=YEL,rot=5); tx('dia pun SETUJU',1160,840,105,a+1.5,b)
    a,b=T['sedap']; tx('eh, MAKAN jugak',170,770,170,a+.4,b,col=YEL)
    a,b=T['mana']; m1,m2=a+2.05,a+5.0; q('"Selamat datang ke..."',420,840,130,a+.05,m1); q('"...apa nama tempat ni?"',380,840,130,m1+.05,m2); tx('KUALA PERLIS!',630,765,190,m2+.05,b,col=YEL)
    a,b=T['laut']; tx('Laut?',170,110,170,a+.05,b); r=tx('ok yang ni BETUL',330,640,150,a+.55,b); r=tx('TAK ADA.',330,790,210,a+1.2,b,col=YEL); emo('\U0001F923',r+40,760,180,a+1.6,b)
    a,b=T['sunset']; tx('tapi SUNSET ada',170,110,160,a+.2,b,col=YEL); tx('ok, dimaafkan',170,820,140,a+1.1,b)
    no('kampung','Rumah cantik?',170,110,150,170,790,220)
    a,b=T['rumah'][0],T['laman'][1]; tx('Warna?',170,110,160,a+.05,b); tx('TAK ADA.',170,820,165,a+.6,b,col=YEL)
    no('putra','Jambatan?',170,800,130,1130,790,170,d=.45)
    no('sungai','View?',170,110,170,960,110,220)
    a,b=T['konvoi']; tx('Teksi?',170,110,170,a+.05,b); tx('TAK ADA.',170,280,190,a+.4,b,col=YEL); r=tx('CHOLEY ada',860,810,170,a+1.0,b); emo('\U0001F60E',r+30,790,160,a+1.5,b)
    no('lambai','Orang RAMAH?',170,790,135,1060,800,190,d=1.0)
    a,b=T['wai']; q('"Kita di mana?"',170,110,150,a+.1,a+1.4); q('"KAMPUNG WAI!!"',400,790,200,a+1.5,b)
    a,b=T['best']; q('"Best tak tadi?"',170,110,140,a+1.0,a+2.15); q('"Best. Dia bawa',170,110,130,a+2.2,b); q('SLOW je lah"',170,260,170,a+2.6,b)
    a,b=T['tunggu']; tx('Esoknya,',170,105,115,a+.1,b); tx('naik bot LAIN pulak',170,225,115,a+.7,b,col=YEL)
    a,b=T['baby']; tx('Sabar?',170,110,150,a+.1,b); tx('TERTIDUR dah',870,820,160,a+.7,b,col=YEL)
    a,b=T['bot']; tx('ok, giliran KAMI',170,110,170,a+.2,b)
    a,b=T['batu']; m=a+2.5; tx('View MAHAL?',170,110,160,a+.1,m); tx('TAK ADA.',170,790,210,a+.8,m,col=YEL)
    a,b=T['laju1']; tx('Bot SLOW?',170,110,160,a+.05,b)
    a,b=T['laju3']; tx('TAK ADA!!!',170,120,200,a+.05,b,col=YEL,rot=4)
    a,b=T['laju4']; tx('BREK pun TAK ADA',170,105,112,a+.1,b,col=YEL)
    no('malam','Diet?',170,110,170,170,790,220)
    a,b=T['geng']; tx('Siapa nak BALIK?',170,110,150,a+.1,b); tx('TAK ADA.',170,270,190,a+.9,b,col=YEL)
    a,b=T['tamat']; tx('Kesimpulan:',170,110,140,a+.1,b); tx('Perlis TAK ADA APA.',170,260,190,a+.6,b,col=YEL); r=tx('jangan bagitahu ORANG',380,650,130,a+2.2,b); emo('\U0001F92B',r+30,650,150,a+3.0,b)
