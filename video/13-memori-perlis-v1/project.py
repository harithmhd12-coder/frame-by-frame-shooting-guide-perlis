EDGE=(160,95)
def P(y): return (0,y,2160,1215)
def H(y): return (0,y,1080,608)
V8,V9='old_vid8.mov','old_vid9.mov'
SHOTS=[
 ('tenang','vid7_v911.mp4',6.0,2.6),
 ('bising','IMG_1675.MOV',45.0,2.4),
 ('tajuk','vid8_IMG_5945.MOV',1.0,3.4),
 ('m1','perlis_IMG_5708.MOV',9.6,2.4),
 ('toreh','perlis_temp_584336.mp4',41.6,2.4),
 ('pakar','perlis_temp_584336.mp4',91.4,2.4),
 ('titik','perlis_temp_676458.mp4',7.4,2.2),
 ('m2','vid3_a959.mp4',15.7,2.6),
 ('sikit','vid3_b982.mp4',8.6,2.4),
 ('m3','vid4_IMG_5771.MOV',2.0,2.6),
 ('pantai','vid4_t096.mp4',3.0,2.4),
 ('tali','vid4_t108.mp4',22.0,2.4),
 ('kumpau','vid4_t108.mp4',71.0,2.8),
 ('m4','wa25_144411.mp4',1.4,2.4,(0,330,576,324)),
 ('bukit','IMG_1404.MOV',14.6,2.4,P(1350)),
 ('payung','IMG_1363.MOV',1.5,2.4,P(1100)),
 ('selfie','wa25_150947.mp4',10.0,2.6),
 ('selfie2','wa25_151643.mp4',11.2,2.4,(0,250,360,202)),
 ('best','IMG_1417.MOV',9.2,3.9),
 ('m5','vid5_v519.mp4',1.0,2.4),
 ('surut','vid5_v304.mp4',4.7,2.8),
 ('siluet','vid5_v424.mp4',36.7,3.3),
 ('sunset','vid5_v392.mp4',31.3,2.8),
 ('m6','vid8_IMG_5944.MOV',0.4,3.8),
 ('hai',V8,7.2,5.75),
 ('henti',V9,18.6,2.8),
 ('naik',V9,30.0,2.2),
 ('m7','vid7_v783.mp4',1.2,2.6),
 ('choley','vid7_v799.mp4',9.0,2.6),
 ('thai','vid7_vn2.mp4',19.0,2.4,(96,0,1728,972)),
 ('wai','lv_0_20261226184401.mp4',3.7,4.5,H(440)),
 ('trafik','vid7_IMG_5898.MOV',24.6,2.8),
 ('m8','IMG_8539.MOV',2.6,2.4,P(1250)),
 ('pelangi','IMG_8542.MOV',8.0,2.4,P(1100)),
 ('m9','IMG_8331.MOV',2.6,2.0,P(1500)),
 ('batu','IMG_1617.MOV',1.6,4.6,P(1500)),
 ('laju','IMG_1624.MOV',16.2,2.6),
 ('jerit','IMG_1675.MOV',2.9,2.0),
 ('selamat','IMG_8358.MOV',5.2,2.6,P(1450)),
 ('m10','IMG_8618.MOV',0.2,2.6,P(1200)),
 ('n1','vid8_IMG_6001.MOV',2.0,1.3),
 ('n2','IMG_1475.MOV',2.0,1.3,P(1450)),
 ('n3','IMG_1393.MOV',1.0,1.3,P(1050)),
 ('tamat','vid8_IMG_6008.MOV',0.6,3.8),
]
AUD={'wai':('wa27_002035.mp4',3.96)}
TURN={}
def no(T,k,n,name,x=170,y=110):
    a,b=T[k]; r=tx(n,x,y,190,a+.05,b,col=YEL); tx(name,r+35,y+35,140,a+.35,b)
def captions(T):
    a,b=T['tenang']; tx('Orang ingat',170,110,130,a+.05,b); tx('Perlis ni TENANG.',170,260,170,a+.5,b)
    a,b=T['bising']; tx('Kami ingat NI.',170,105,130,a+.05,b,col=YEL)
    a,b=T['tajuk'];  tx('MEMORI PERLIS',430,110,200,a+.05,b,col=YEL); tx('yang TAK MASUK dalam gambar',230,770,125,a+1.0,b)
    no(T,'m1','1','kebun GETAH')
    a,b=T['toreh'];  tx('baru 5 MINIT pegang pisau...',170,810,125,a+.1,b)
    a,b=T['pakar'];  tx('dah rasa macam PAKAR',170,785,150,a+.1,b,col=YEL)
    a,b=T['titik'];  tx('hasil:',1300,560,120,a+.1,b); tx('SETITIK',1300,700,150,a+.5,b,col=YEL)
    no(T,'m2','2','SARAPAN')
    a,b=T['sikit'];  tx('niat: makan SIKIT je',170,810,135,a+.1,b)
    no(T,'m3','3','TASIK')
    a,b=T['pantai']; tx('datang nak MANCING',170,110,150,a+.1,b)
    a,b=T['tali'];   tx('3 orang, 1 SIMPUL',600,800,140,a+.1,b)
    a,b=T['kumpau']; r=tx('masih KUMPAU',170,110,180,a+.5,b,col=YEL); emo('\U0001F923',r+30,110,170,a+1.3,b)
    no(T,'m4','4','NAIK BOT')
    a,b=T['bukit'];  tx('view macam WALLPAPER',170,110,140,a+.1,b)
    a,b=T['payung']; tx('payung je yang TAK PANAS',200,780,135,a+.1,b)
    a,b=T['selfie']; tx('SATU je ni. last.',170,800,150,a+.1,b)
    a,b=T['selfie2'];tx('TAK LAST pun',480,800,170,a+.1,b,col=YEL)
    a,b=T['best'];   q('"Best tak tadi?"',170,110,140,a+1.0,a+2.15); q('"Best. Dia bawa',170,110,130,a+2.2,b); q('SLOW je lah"',170,260,170,a+2.6,b)
    no(T,'m5','5','KUALA PERLIS')
    a,b=T['surut'];  tx('datang nak tengok LAUT',170,110,130,a+.1,b); tx('laut dah BALIK',170,290,150,a+1.1,b,col=YEL)
    a,b=T['siluet']; q('"Tak siluet ke?"',170,110,130,a+.1,a+1.6); q('"Takde siluet ni."',900,110,130,a+1.65,b)
    a,b=T['sunset']; tx('ok yang ni memang MENANG',170,110,140,a+.1,b)
    no(T,'m6','6','SAWAH')
    a,b=T['hai'];    q('"Hai, kita kat Kuala Perlis"',170,100,115,a+.15,a+1.75); q('"Kita kat MANA?"',170,100,112,a+1.8,a+3.1); q('"Kita kat Kuala Perlis..."',170,100,115,a+3.15,b); tx('ni SAWAH',1000,790,170,a+3.9,b,col=YEL)
    a,b=T['henti'];  q('"Eh, BERHENTI!"',170,110,190,a+.55,b)
    a,b=T['naik'];   tx('terus TUMPANG',170,110,170,a+.1,b,col=YEL)
    no(T,'m7','7','KAMPUNG WAI')
    a,b=T['choley']; tx('kena KEJAR choley',170,110,150,a+.1,b)
    a,b=T['thai'];   q('"Ok guys, ni THAILAND eh"',170,820,130,a+.5,b)
    a,b=T['wai'];    q('"Kita di mana?"',170,110,150,a+.1,a+1.4); q('"KAMPUNG WAI!!"',400,790,200,a+1.5,b)
    a,b=T['trafik']; tx('sungai pun ada TRAFIK',170,110,150,a+.1,b)
    no(T,'m8','8','rumah WARNA-WARNI')
    a,b=T['pelangi'];tx('pelangi TAK PAYAH tunggu hujan',200,780,125,a+.1,b)
    no(T,'m9','9','BOT. lagi.')
    a,b=T['batu'];   tx('mula-mula CANTIK...',170,110,150,a+.1,a+2.4)
    a,b=T['laju'];   tx('yang ni',170,105,120,a+.1,b); tx('TAK SLOW',170,240,160,a+.5,b,col=YEL)
    a,b=T['selamat'];tx('SELAMAT.',1240,330,120,a+.3,b,col=YEL); tx('semua ADA.',1240,475,115,a+.8,b)
    no(T,'m10','10','MAKAN. lagi.',850,760)
    a,b=T['n1']; tx('SAWAH dia',170,110,170,a+.05,b)
    a,b=T['n2']; tx('SUNGAI dia',170,110,170,a+.05,b)
    a,b=T['n3']; tx('BUKIT dia',170,110,170,a+.05,b)
    a,b=T['tamat']; tx('korang ingat yang',170,110,150,a+.1,b); tx('NOMBOR BERAPA?',170,270,190,a+.9,b,col=YEL)
