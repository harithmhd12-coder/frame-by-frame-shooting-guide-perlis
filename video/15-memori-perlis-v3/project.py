EDGE=(150,95); PRINT=True
FONT={'big':'../../fonts/Gloock-Regular.ttf','pen':'../../fonts/Inter-SemiBold.ttf'}
def P(y): return (0,y,2160,1215)
def H(y): return (0,y,1080,608)
V8,V9='old_vid8.mov','old_vid9.mov'
SHOTS=[
 ('tenang','vid7_v911.mp4',6.0,2.6),
 ('bising','IMG_8490.MOV',12.9,2.6,P(1050)),
 ('tajuk','vid8_IMG_5945.MOV',1.0,3.4),
 ('mula','d1_2254.mp4',0.4,2.2),
 ('lambai','d1_2254.mp4',4.3,2.8),
 ('bas','d1_0747.mp4',3.0,2.8),
 ('lauk','d1_0916.mp4',0.0,2.6),
 ('sikit','vid3_b982.mp4',8.6,2.4),
 ('m2','vid3_a959.mp4',15.7,2.6),
 ('m1','perlis_IMG_5708.MOV',9.6,2.4),
 ('toreh','perlis_temp_584336.mp4',41.6,2.4),
 ('pakar','perlis_temp_584336.mp4',91.4,2.4),
 ('titik','perlis_temp_676458.mp4',7.4,2.2),
 ('m3','vid4_IMG_5771.MOV',2.0,2.6),
 ('pantai','vid4_t096.mp4',3.0,2.4),
 ('tali','vid4_t108.mp4',22.0,2.4),
 ('kumpau','vid4_t108.mp4',71.0,2.8),
 ('haluan','d1_1445.mp4',62.0,2.6),
 ('geng','d1_1421.mp4',8.0,2.4),
 ('wall','d1_1445.mp4',96.5,2.8),
 ('payung','IMG_1363.MOV',1.5,2.4,P(1100)),
 ('satu','d1_1433.mp4',6.6,2.6),
 ('ramai','d1_1421.mp4',22.6,2.6),
 ('best','IMG_1417.MOV',9.2,3.9),
 ('m5','vid5_v519.mp4',1.0,2.4),
 ('surut','vid5_v304.mp4',4.7,2.8),
 ('siluet','vid5_v424.mp4',36.7,3.3),
 ('sunset','vid5_v392.mp4',31.3,2.8),
 ('m6','vid8_IMG_5944.MOV',0.4,3.8),
 ('hai',V8,7.2,5.75),
 ('jalan','sw_0791.MOV',7.0,3.0),
 ('lari','vid8_v033.mp4',0.05,3.1,(288,60,1632,918)),
 ('henti',V9,18.6,2.8),
 ('naik',V9,30.0,2.2),
 ('m7','vid7_v783.mp4',1.2,2.6),
 ('choley','vid7_v799.mp4',9.0,2.6),
 ('thai','vid7_vn2.mp4',19.0,2.4,(96,0,1728,972)),
 ('wai','lv_0_20261226184401.mp4',3.7,4.5,H(440)),
 ('trafik','vid7_IMG_5898.MOV',24.6,2.8),
 ('m8','IMG_8539.MOV',2.6,2.4,P(1250)),
 ('pelangi','IMG_8542.MOV',8.0,2.4,P(1100)),
 ('m9','IMG_1584.MOV',1.0,2.4,P(1750)),
 ('batu','IMG_1617.MOV',1.6,4.6,P(1500)),
 ('laju','IMG_1624.MOV',16.2,3.0),
 ('selamat','IMG_8358.MOV',5.2,2.6,P(1450)),
 ('m10','IMG_8618.MOV',0.2,2.6,P(1200)),
 ('m11','dji_c1.mp4',17.0,2.1,(0,315,1080,608)),
 ('beruang','dji_c1.mp4',0.0,2.8,(0,470,1080,608)),
 ('penonton','dji_c1.mp4',8.0,2.4,(0,190,1080,608)),
 ('balik','dji_c1.mp4',20.0,2.0,(0,520,1080,608)),
 ('n1','sw_6112.MOV',0.0,1.6),
 ('n2','IMG_8331.MOV',1.1,1.4,P(1550)),
 ('n3','vid7_IMG_5881.MOV',1.0,1.4),
 ('tamat','vid8_v567.mp4',2.2,4.0),
]
AUD={'bas':('bas_low.mp4',3.0),'n1':('vid8_IMG_5943.MOV',3.5),'n3':('vid8_IMG_5943.MOV',1.0),'wai':('wa27_002035.mp4',3.96),'beruang':('dji_c1.mp4',19.1),'penonton':('dji_c1.mp4',21.9),'balik':('dji_c1.mp4',24.3)}   # the song runs on under the four bear shots
TURN={}
def captions(T):
    G=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,col=c)              # Gloock: titles and punch lines
    I=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,font='pen',col=c)   # Inter: small lines and what people say
    def no(k,n,name,y=110):
        a,b=T[k]; I(f'MEMORI {n}',164,y,42,a+.05,b,YEL); G(name,160,y+62,130,a+.25,b)
    a,b=T['tenang']; I('Orang ingat',164,110,60,a+.05,b); G('Perlis ni tenang.',160,195,150,a+.4,b)
    a,b=T['bising']; G('Kami ingat ni.',160,97,118,a+.05,b,YEL)
    a,b=T['tajuk'];  G('Memori Perlis',160,110,210,a+.05,b,YEL); I('yang tak masuk dalam gambar',168,345,64,a+.9,b)
    no('mula',1,'Bertolak')
    a,b=T['lambai']; I('"Lambai-lambai semua, eh!"',164,890,68,a+.1,b)
    a,b=T['bas'];    I('Tidur kejap, buka mata',164,110,64,a+.1,b); G('dah nampak sawah.',160,200,130,a+.9,b,YEL)
    no('lauk',2,'Sarapan',780)
    no('m1',3,'Kebun getah')
    a,b=T['toreh'];  I('Baru 5 minit pegang pisau...',164,890,64,a+.1,b)
    a,b=T['pakar'];  G('Dah rasa macam pakar',160,850,115,a+.1,b,YEL)
    a,b=T['titik'];  I('Hasil:',1262,700,60,a+.1,b); G('Setitik.',1258,785,150,a+.5,b,YEL)
    a,b=T['m2'];     G('Kuih pun masuk.',160,110,120,a+.1,b)
    a,b=T['sikit'];  I('Niat: makan sikit je',164,890,64,a+.1,b)
    no('m3',4,'Tasik')
    a,b=T['pantai']; G('Datang nak mancing',160,110,120,a+.1,b)
    a,b=T['tali'];   G('3 orang, 1 simpul',560,850,120,a+.1,b)
    a,b=T['kumpau']; r=G('masih KUMPAU',160,110,150,a+.4,b,YEL); emo('\U0001F923',r+30,100,140,a+1.2,b)
    no('haluan',5,'Naik bot')
    a,b=T['geng'];   I('Semua senyap. Layan angin.',164,110,64,a+.1,b)
    a,b=T['wall'];  G('View macam wallpaper',160,110,115,a+.1,b)
    a,b=T['payung']; I('Payung je yang tak panas',164,890,64,a+.1,b)
    a,b=T['satu']; I('Satu gambar je. Last.',164,890,68,a+.1,b)
    a,b=T['ramai'];  G('Tak last pun.',160,110,140,a+.1,b,YEL)
    a,b=T['best'];   I('"Best tak tadi?"',164,110,68,a+1.0,a+2.15); I('"Best. Dia bawa',164,110,68,a+2.2,b); G('slow je lah."',160,205,125,a+2.6,b)
    no('m5',6,'Kuala Perlis')
    a,b=T['surut'];  I('Datang nak tengok laut',164,110,64,a+.1,b); G('Laut dah balik.',160,200,140,a+1.1,b,YEL)
    a,b=T['siluet']; I('"Tak siluet ke?"',164,110,68,a+.1,a+1.6); I('"Takde siluet ni."',1000,110,68,a+1.65,b)
    a,b=T['sunset']; G('Ok, yang ni memang menang',160,110,110,a+.1,b)
    no('m6',7,'Sawah')
    a,b=T['hai'];    I('"Hai, kita kat Kuala Perlis"',164,110,58,a+.15,a+1.75); I('"Kita kat mana?"',164,110,58,a+1.8,a+3.1); I('"Kita kat Kuala Perlis..."',164,110,58,a+3.15,b); G('Ni sawah.',1000,820,140,a+3.9,b,YEL)
    a,b=T['jalan'];  I('Mula-mula jalan santai...',164,110,64,a+.1,b)
    a,b=T['lari'];   I('Nampak ada kereta, terus',904,770,56,a+.05,b); G('LARI ANAK',900,840,150,a+.4,b,YEL)
    a,b=T['henti'];  G('"Eh, berhenti!"',160,110,150,a+.55,b)
    a,b=T['naik'];   G('Terus tumpang.',160,110,150,a+.1,b,YEL)
    no('m7',8,'Kampung Wai')
    a,b=T['choley']; G('Kena kejar choley',160,110,125,a+.1,b)
    a,b=T['thai'];   I('"Ok guys, ni Thailand eh"',164,880,68,a+.5,b)
    a,b=T['wai'];    I('"Kita di mana?"',164,110,72,a+.1,a+1.4); G('"KAMPUNG WAI!!"',330,825,160,a+1.5,b)
    a,b=T['trafik']; G('Sungai pun ada trafik',160,110,120,a+.1,b)
    no('m8',9,'Rumah warna-warni')
    a,b=T['pelangi'];I('Pelangi tak payah tunggu hujan',164,890,64,a+.1,b)
    no('m9',10,'Bot. Lagi.',780)
    a,b=T['batu'];   I('Mula-mula cantik...',164,110,68,a+.1,a+2.4)
    a,b=T['laju'];   I('Yang ni',164,110,60,a+.1,b); G('tak slow.',160,190,130,a+.5,b,YEL)
    a,b=T['selamat'];G('Selamat.',1240,350,115,a+.3,b,YEL); I('Semua ada.',1244,480,60,a+.8,b)
    no('m10',11,'Makan. Lagi.',760)
    no('m11',12,'Pasar terapung',760)
    a,b=T['beruang']; I('Beruang dah bagi habis...',164,890,64,a+.1,b)
    a,b=T['penonton']; I('Penonton:',164,770,60,a+.1,b); G('tak terkesan.',160,845,120,a+.6,b,YEL)
    a,b=T['balik']; G('Ok, beruang balik dulu',160,850,110,a+.1,b)
    a,b=T['n1']; G('Sawah dia',160,110,140,a+.05,b)
    a,b=T['n2']; G('Sungai dia',160,110,140,a+.05,b)
    a,b=T['n3']; G('Bukit dia',160,110,140,a+.05,b)
    a,b=T['tamat']; I('Korang ingat yang',164,110,64,a+.1,b); G('nombor berapa?',160,200,160,a+.7,b,YEL)
