D='dji_export_20261226_125357_1798261051291_editor.mp4'
EDGE=(160,95)
def H(y): return (0,y,1080,608)
F,L,R,W='old_vid3.mov','old_vid5.mov','old_vid8.mov','old_vid9.mov'
def P(y): return (0,y,2160,1215)
def w360(y): return (0,y,360,202)
SHOTS=[
 ('dewasa','IMG_1624.MOV',0.0,2.0),
 ('baby','vid5_v392.mp4',17.2,2.6),
 ('tajuk','IMG_1393.MOV',1.0,3.2,P(1050)),
 ('rules','vid4_IMG_5777.MOV',5.3,2.2),
 # HARI 1 (25 Dis)
 ('h1','old_perlis.mov',8.3,2.2),
 ('susu','old_perlis.mov',0.0,2.0),
 ('tipu','vid4_IMG_5777.MOV',7.7,2.2),
 ('beratur','vid3_a959.mp4',12.6,2.4),
 ('makan',F,19.4,2.2),
 ('tapis','vid3_d004.mp4',17.2,2.6),
 ('reject',F,28.4,2.6),
 ('tali','vid4_t108.mp4',10.0,2.6),
 ('healing','vid4_t162.mp4',46.0,2.4),
 ('ikan','vid4_IMG_5782.MOV',1.0,2.2),
 ('kumpau','vid4_IMG_5777.MOV',11.8,2.4),
 ('tasik','IMG_1404.MOV',12.4,2.6,P(1350)),
 ('pose','IMG_1384.MOV',0.2,2.6,P(1650)),
 ('g1','g1.jpg',None,0.7,(960,1650,1920)),
 ('g2','g2.jpg',None,0.7,(540,420,1080)),
 ('g3','g3.jpg',None,0.7,(960,1500,1920)),
 ('g4','g4.jpg',None,1.6,(1280,720,2560)),
 ('best','IMG_1417.MOV',9.2,3.9),
 ('r1','vid5_v392.mp4',7.6,2.6),
 ('mana',L,6.35,6.8),
 ('re1','vid5_v424.mp4',44.0,2.4),
 ('sunset',L,42.1,2.6),
 ('gaji','vid4_IMG_5783.MOV',5.0,3.2),
 ('esok','vid5_v392.mp4',25.5,2.6),
 # HARI 2 (26 Dis)
 ('h2',W,4.5,2.6),
 ('r2','wa26_182919.mp4',3.2,3.0,(0,340,464,261)),
 ('couple',R,0.0,4.4),
 ('kereta',W,26.6,2.6),
 ('choley','IMG_8484.MOV',0.2,2.4,P(850)),
 ('r3','IMG_8490.MOV',5.6,3.8,P(1100)),
 ('wai','lv_0_20261226184401.mp4',3.7,4.5,H(440)),
 ('re3','wa26_103756.mp4',23.2,2.6,w360(170)),
 ('bukit','vid7_IMG_5880.MOV',1.0,2.4),
 ('sungai','IMG_1475.MOV',0.8,2.4,P(1450)),
 ('pelangi','IMG_8540.MOV',0.3,2.4,P(1000)),
 ('rehat','wa26_190121.mp4',22.6,3.2,w360(200)),
 ('tidur',D,20.0,2.9),
 ('naik','IMG_1584.MOV',1.0,2.2,P(1500)),
 ('jerit','IMG_1675.MOV',2.9,2.2),
 ('laju1','IMG_1619.MOV',0.0,2.4),
 ('batu','IMG_1617.MOV',1.6,4.6,P(1500)),
 ('bot','video_20261226_131114.mp4',2.0,2.6,H(620)),
 ('kira','sawah.jpg',None,2.8,(2048,1152,4096)),
 ('malam','IMG_8618.MOV',3.2,2.5,P(1300)),
 ('h3','vid3_d004.mp4',2.4,3.6),
]
AUD={'wai':('wa27_002035.mp4',3.96),'g1':('IMG_1363.MOV',3.0),'g2':('IMG_1363.MOV',3.7),'g3':('IMG_1363.MOV',4.4),'g4':('IMG_1363.MOV',5.1),'kira':('IMG_8490.MOV',14.0)}
TURN={}
def captions(T):
    a,b=T['dewasa']; tx('Ini ORANG',170,100,130,a+.05,b); tx('DEWASA.',170,235,150,a+.4,b,col=YEL)
    a,b=T['baby'];   tx('Ini yang kena',170,650,120,a+.1,b); tx('JAGA diorang.',170,790,135,a+.6,b,col=YEL)
    a,b=T['tajuk'];  tx('BABY JAGA ORANG DEWASA',200,110,140,a+.1,b,col=YEL); tx('recap 3 HARI kat Perlis',480,800,125,a+1.1,b)
    a,b=T['rules'];  tx('Peraturan',1270,560,120,a+.1,b); tx('3 JE.',1270,700,170,a+.5,b,col=YEL)
    # hari 1
    a,b=T['h1'];     tx('HARI 1',170,110,230,a+.05,b,col=YEL)
    a,b=T['susu'];   tx('eh, SUSU!!',170,770,170,a+.1,b,col=YEL)
    a,b=T['tipu'];   tx('TIPU.',170,810,150,a+.1,b,col=YEL); tx('tu GETAH',1290,820,125,a+.6,b)
    a,b=T['beratur'];tx('diorang LAPAR. ok, MAKAN dulu',240,795,120,a+.1,b)
    a,b=T['makan'];  tx('time makan je SENYAP',170,810,140,a+.1,b)
    a,b=T['tapis'];  tx('makanan kena CHECK dulu',170,820,125,a+.1,b)
    a,b=T['reject']; tx('REJECT!!',1140,600,190,a+.7,b,col=YEL,rot=5)
    a,b=T['tali'];   tx('lepas tu diorang main TALI',200,795,130,a+.1,b)
    a,b=T['healing'];tx('yang ni HEALING',900,110,130,a+.1,b)
    a,b=T['ikan'];   tx('ikan punya BANYAK...',420,420,150,a+.1,b)
    a,b=T['kumpau']; tx('masih',170,110,120,a+.2,b,col=YEL); r=tx('KUMPAU',170,250,140,a+.5,b,col=YEL); emo('\U0001F923',r+25,250,130,a+1.1,b)
    a,b=T['tasik'];  tx('ok, bawa tengok VIEW',170,110,140,a+.1,b)
    a,b=T['pose'];   tx('terus MINTA GAMBAR',170,110,135,a+.1,b)
    a,b=T['g1'][0],T['g3'][1]; tx('SATU lagi! SATU lagi!',400,770,155,a+.05,b,col=YEL)
    a,b=T['g4'];     tx('ok LAST',700,110,170,a+.05,b)
    a,b=T['best'];   q('"Best tak tadi?"',170,110,140,a+1.0,a+2.15); q('"Best. Dia bawa',170,110,130,a+2.2,b); q('SLOW je lah"',170,260,170,a+2.6,b)
    a,b=T['r1'];     tx('Peraturan 1:',170,110,120,a+.1,b); tx('jangan HILANG',170,250,135,a+.5,b,col=YEL)
    a,b=T['mana']; m1,m2=a+2.05,a+5.0; q('"Selamat datang ke..."',420,840,130,a+.05,m1); q('"...apa nama tempat ni?"',380,840,130,m1+.05,m2); q('"KUALA PERLIS!"',630,790,150,m2+.05,b)
    a,b=T['re1'];    tx('diorang pun',170,560,105,a+.1,b); tx('TAK TAHU',170,690,125,a+.5,b,col=YEL); tx('kat mana',170,835,105,a+.9,b)
    a,b=T['sunset']; tx('nasib baik CANTIK',170,110,160,a+.1,b)
    a,b=T['gaji'];   tx('Gaji hari ni:',170,680,125,a+.1,b); tx('COKLAT SEBATANG',170,820,140,a+.8,b,col=YEL)
    a,b=T['esok'];   tx('esok kena jaga LAGI',170,820,130,a+.3,b)
    # hari 2
    a,b=T['h2'];     tx('HARI 2',170,110,230,a+.05,b,col=YEL)
    a,b=T['r2'];     tx('Peraturan 2:',930,650,120,a+.1,b); tx('PEGANG TANGAN',930,790,135,a+.5,b,col=YEL)
    a,b=T['couple']; tx('pandai pun',1250,110,130,a+1.2,a+2.6); q('"Boleh pulak ADA KERETA LALU"',200,110,130,a+2.65,b)
    a,b=T['kereta']; tx('hampir LULUS',170,790,160,a+.3,b,col=YEL)
    a,b=T['choley']; tx('hari ni naik CHOLEY',240,835,125,a+.1,b)
    a,b=T['r3'];     tx('Peraturan 3: jangan JERIT',170,795,140,a+.1,b,col=YEL)
    a,b=T['wai'];    q('"Kita di mana?"',170,110,150,a+.1,a+1.4); q('"KAMPUNG WAI!!"',400,790,200,a+1.5,b)
    a,b=T['re3'];    tx('SEMUA JERIT.',170,800,160,a+.5,b,col=YEL)
    a,b=T['bukit'];  tx('Tips: kalau diorang BISING',170,110,130,a+.1,b)
    a,b=T['sungai']; tx('tunjuk SUNGAI',170,790,160,a+.1,b)
    a,b=T['pelangi'];tx('bagi panjat TANGGA',170,770,145,a+.1,b)
    a,b=T['rehat'];  tx('masa REHAT kami',170,845,125,a+.1,b,col=YEL)
    a,b=T['tidur'];  tx('semalam kata SLOW...',170,110,120,a+.1,b); tx('boleh TIDUR',870,850,130,a+1.0,b,col=YEL)
    a,b=T['naik'];   tx('eh. BOT lagi?',170,110,150,a+.1,b)
    a,b=T['laju1'];  tx('BARU LELAP',170,105,125,a+.1,b); tx('MATA!!',170,240,160,a+.5,b,col=YEL)
    a,b=T['batu'];   tx('cepat, tunjuk VIEW',170,110,150,a+.1,a+2.4)
    a,b=T['bot'];    r=tx('pandai dah BYE BYE',170,110,150,a+.1,b,col=YEL); emo('\U0001F44F',r+30,100,150,a+1.0,b)
    a,b=T['kira'];   tx('kira kepala...',170,110,140,a+.1,b); tx('CUKUP. semua ADA.',170,260,150,a+.9,b,col=YEL)
    a,b=T['malam'];  tx('diorang KENYANG. kami PENAT.',170,800,115,a+.1,b)
    a,b=T['h3'];     tx('HARI 3:',170,610,170,a+.1,b,col=YEL); r=tx('siapa nak GANTI SHIFT?',170,800,130,a+.9,b); emo('\U0001F62E\u200D\U0001F4A8',r+30,820,140,a+2.0,b)
