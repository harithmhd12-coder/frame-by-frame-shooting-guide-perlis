EDGE=(150,95); PRINT=True
FONT={'big':'../../fonts/Gloock-Regular.ttf','pen':'../../fonts/Inter-SemiBold.ttf'}
GRED='alpen'      # sinematik gelap dan hangat, gred_alpen.py
LOG={'d1_2254.mp4','d1_0747.mp4','d1_0916.mp4','d1_0918.mp4'}      # rakaman DJI log: ditukar ke warna biasa dahulu
GRED_OPT={k:{'angkat_bayang':6} for k in ('mula','lambai','sengih','hilang','haihai','tingkap','lauk','peace','sikit','pandang','sekali')}
for k,v in (('peace',1.35),('pandang',1.35),('tingkap',1.25),('lauk',1.15),('sikit',1.15)): GRED_OPT[k]['terang']=v      # >1 = muka lebih cerah
GRED_OPT['atas']={'angkat_bayang':8}; GRED_OPT['sekali']={'angkat_bayang':8}; GRED_OPT['siluet']={'angkat_bayang':7,'baiki_kulit':.85}
for k in ('nelayan','subuh','dua','udang2','turunlah'): GRED_OPT[k]={'angkat_bayang':8}
for k in 'lidah ungu driver babai intip sembang tenung semua artis abang larat catwalk juara cuba van'.split(): GRED_OPT.setdefault(k,{})['kulit_terang']=True
for k in ('pakcik','try','lama','baik','nipis','toreh','kulit','tunggu'): GRED_OPT.setdefault(k,{})['angkat_bayang']=6
for k in ('taknampak','kabus','kabus2','rumah','redup','skyview','jerai','emas'): GRED_OPT.setdefault(k,{})['langit_rata']=True
GRED_OPT['keluar']={'kain_krim':True}
X='dji_export_20261226_125357_1798261051291_editor.mp4'
def P(y): return (0,y,2160,1215)
def H(y): return (0,y,1080,608)
Z=(200,215,960,540)
V9='old_vid9.mov'
PETA=['peta_'+k for k in 'hook mula sarapan getah tasik kuala wai warna sawah jeti pasar jerai tamat'.split()]      # map rides, made with the scripts in peta/
SIAP={k+'.mp4' for k in PETA}
SHOTS=[
 # cangkuk
 ('peta_hook','peta_hook.mp4',0,3.6),
 ('sempadan','vid7_vn2.mp4',26.7,2.4),
 ('nara','vid7_vn2.mp4',29.45,3.55),
 ('tajuk','vid8_IMG_5945.MOV',1.0,3.2),
 # malam bertolak
 ('peta_mula','peta_mula.mp4',0,4.8),
 ('mula','d1_2254.mp4',0.4,2.8),
 ('lambai','d1_2254.mp4',3.6,3.5),
 ('haihai','d1_2254.mp4',7.4,1.7),
 ('sengih','d1_2254.mp4',10.0,1.6),
 ('hilang','d1_2254.mp4',12.4,2.75),
 # hari 1
 ('bas','d1_0747.mp4',3.0,2.6),
 ('tingkap','d1_0747.mp4',23.0,2.4),
 ('peta_sarapan','peta_sarapan.mp4',0,4.9),
 ('lauk','d1_0916.mp4',0.0,2.4),
 ('peace','d1_0916.mp4',10.9,2.2),
 ('apam','vid3_a959.mp4',15.7,2.6),
 ('bayar','vid3_a959.mp4',24.36,4.5),
 ('pandang','d1_0918.mp4',1.0,2.6),
 ('suap','vid3_d004.mp4',34.2,3.45),
 ('sedap','vid3_d004.mp4',43.4,2.6),
 ('senyap','vid3_b982.mp4',0.2,2.2),
 ('berlari','d1_0916.mp4',28.9,3.2),
 ('kuah','vid3_b982.mp4',8.6,2.4),
 ('sikit','d1_0916.mp4',41.3,2.1),
 ('peta_getah','peta_getah.mp4',0,4.1),
 ('m1','perlis_IMG_5708.MOV',9.6,2.2),
 ('pakcik','perlis_temp_584336.mp4',8.4,5.3),
 ('atas','perlis_temp_685969.mp4',2.9,3.85),
 ('sekali','perlis_temp_685969.mp4',26.9,3.5),
 ('try','perlis_temp_584336.mp4',13.7,3.9),
 ('lama','perlis_temp_584336.mp4',18.9,4.5),
 ('baik','perlis_temp_584336.mp4',62.9,4.45),
 ('nipis','perlis_temp_584336.mp4',68.5,3.4),
 ('toreh','perlis_temp_584336.mp4',102.42,2.55),
 ('kulit','perlis_temp_584336.mp4',112.3,4.3),
 ('titik','perlis_temp_676458.mp4',7.4,2.0),
 ('hasil','perlis_IMG_5711.MOV',16.2,5.6),
 ('peta_tasik','peta_tasik.mp4',0,4.3),
 ('misi','vid4_t038.mp4',33.9,4.2),
 ('bass','vid4_t038.mp4',38.1,4.5),
 ('sorok','vid4_t038.mp4',42.9,7.1),
 ('tengok','vid4_t038.mp4',51.2,2.9),
 ('kumpau','vid4_t108.mp4',22.0,2.6),
 ('pulau','vid4_t162.mp4',68.5,4.7),
 ('geng','d1_1421.mp4',8.0,2.4),
 ('payung','d1_1421.mp4',20.2,2.2),
 ('haluan','d1_1445.mp4',62.0,2.4),
 ('intai','d1_1445.mp4',29.7,2.4),
 ('wall','d1_1445.mp4',96.5,2.4),
 ('masuk','d1_1433.mp4',0.1,8.4),
 ('ramai','d1_1421.mp4',22.6,2.7),
 ('selfie','wa25_150947.mp4',10.8,5.2),
 ('best','IMG_1417.MOV',7.4,5.6),
 ('peta_kuala','peta_kuala.mp4',0,4.9),
 ('jalan','vid5_v424.mp4',0.9,2.7),
 ('mana','vid5_v424.mp4',20.08,6.8),
 ('siluet','vid5_v424.mp4',36.7,3.3),
 ('sunset','vid5_v392.mp4',31.3,2.9),
 # hari 2: Kampung Wai
 ('peta_wai','peta_wai.mp4',0,4.6),
 ('cakap','vid7_vn2.mp4',5.8,2.3),
 ('choley','d2_463184.mp4',4.2,2.6),
 ('grup','d2_463184.mp4',47.9,4.2),
 ('lidah','d2_463248.mp4',28.0,2.0),
 ('ungu','d2_463248.mp4',33.0,4.6),
 ('driver','d2_463272.mp4',3.7,1.2),
 ('hijau','d2_463272.mp4',6.9,1.5),
 ('kuromi','d2_463294.mp4',24.2,2.4),
 ('nombor','d2_463341.mp4',1.2,1.6),
 ('potong','d2_463356.mp4',0.2,2.8),
 ('babai','d2_463379.mp4',25.2,4.2),
 ('intip','d2_463314.mp4',31.0,2.2),
 ('sungai','d2_463401.mp4',26.0,2.4),
 ('lalu','d2_463429.mp4',24.0,2.8),
 ('emas','d2_463451.mp4',0.6,2.4),
 ('sampai','vid7_vn2.mp4',14.9,2.3),
 ('bising','IMG_8490.MOV',12.9,2.2,P(1050)),
 ('parking','d2_463472.mp4',10.6,3.4),
 ('thai','vid7_vn2.mp4',19.0,2.4,(96, 0, 1728, 972)),
 ('kat','vid7_vn2.mp4',23.0,3.2),
 ('pagar','vid7_vn2.mp4',33.0,2.4),
 ('tulisan','vid7_vn2.mp4',35.4,3.3),
 ('jangan','vid7_vn2.mp4',43.7,2.2),
 ('bg','vid7_vn2.mp4',58.55,2.85),
 ('biru','d2_463533.mp4',0.2,2.2),
 ('sembang','d2_463513.mp4',0.2,2.2),
 ('tenung','d2_463499.mp4',2.5,1.6),
 ('semua','d2_463573.mp4',0.6,5.8),
 ('wai','lv_0_20261226184401.mp4',3.56,4.55,H(440)),
 ('gerak','d2_463593.mp4',0.4,2.0),
 ('balik2','d2_463610.mp4',0.2,1.9),
 # terusan
 ('kitanaik','d2_464937.mp4',0.0,5.2),
 ('jerung','d2_464994.mp4',5.2,4.6),
 ('terowong','d2_465011.mp4',0.6,2.2),
 ('penuh','d2_465029.mp4',3.4,2.8),
 ('terusan','d2_465102.mp4',0.8,2.6),
 # kampung warna-warni
 ('peta_warna','peta_warna.mp4',0,4.3),
 ('m8','d2_465122.mp4',17.6,2.4),
 ('tujuh','d2_465122.mp4',4.8,8.0),
 ('sempat','d2_465209.mp4',0.7,2.0),
 ('nelayan','d2_465209.mp4',12.0,11.6),
 ('subuh','d2_465209.mp4',37.8,4.2),
 ('subuh2','d2_465912.mp4',3.0,7.2),
 ('subuh3','d2_465935.mp4',3.8,5.8),
 ('dua','d2_465209.mp4',71.8,5.6),
 ('udang','d2_465535.mp4',11.5,2.5,(300, 0, 1312, 738)),
 ('udang2','d2_465209.mp4',91.7,4.2),
 ('turunlah','d2_465209.mp4',104.7,8.2),
 ('artis','d2_465535.mp4',57.0,2.0),
 ('abang','d2_465535.mp4',63.9,5.9),
 ('putra','d2_465535.mp4',70.0,5.9),
 ('tangga','d2_465649.mp4',59.0,2.8),
 ('larat','d2_465649.mp4',93.9,6.6),
 ('baloi','d2_465649.mp4',148.0,3.6),
 ('pelangi','d2_466092.mp4',9.6,2.2),
 ('turun2','d2_466138.mp4',62.0,2.4),
 ('ketiga','d2_466178.mp4',11.7,2.6),
 ('datang','d2_466178.mp4',23.8,2.1),
 # sawah
 ('peta_sawah','peta_sawah.mp4',0,4.3),
 ('m6','vid8_IMG_5944.MOV',0.4,2.6),
 ('kosong','vid8_IMG_5947.MOV',17.0,5.5,(0,635,1080,608)),
 ('alam','vid8_v011.mp4',19.7,5.7,(440,330,1200,675)),
 ('pulak','vid8_v044.mp4',12.0,4.4),
 ('cepat','vid8_v044.mp4',32.7,3.5,Z),
 ('ada','vid8_v044.mp4',42.0,3.2,(330,290,704,396)),
 ('keluar','vid8_v044.mp4',50.45,6.75),
 ('lari','vid8_v033.mp4',0.05,2.9,(288, 60, 1632, 918)),
 ('henti',V9,18.6,2.8),
 ('naik',V9,30.0,2.0),
 ('signboard','vid8_v567.mp4',26.0,2.6),
 ('tiba','vid8_v567.mp4',32.8,2.6),
 # bot
 ('peta_jeti','peta_jeti.mp4',0,4.1),
 ('jeti',X,34.6,2.2),
 ('tunggu',X,0.2,4.9),
 ('angsa','d2_466230.mp4',0.4,2.6),
 ('cukup','IMG_1584.MOV',5.1,3.7,P(1500)),
 ('batu','IMG_1617.MOV',1.6,3.4,(0, 1500, 2160, 1215)),
 ('laju','IMG_1624.MOV',16.2,2.4),
 ('selamat','IMG_8358.MOV',5.2,2.2,(0, 1450, 2160, 1215)),
 # Pasar Terapung
 ('peta_pasar','peta_pasar.mp4',0,4.6),
 ('terapung','d2_466290.mp4',0.2,2.6),
 ('air','d2_466290.mp4',24.2,2.4),
 ('lovep','d2_466315.mp4',2.6,3.0),
 ('beruang','dji_c1.mp4',0.0,2.8,(0,470,1080,608)),
 ('penonton','dji_c1.mp4',8.0,2.2,(0,190,1080,608)),
 ('cuba','d2_466406.mp4',11.4,2.6),
 ('rehat','d2_466389.mp4',0.2,3.2),
 ('balik','dji_c1.mp4',20.0,2.0,(0,520,1080,608)),
 ('m10','IMG_8618.MOV',0.2,2.0,(0, 1200, 2160, 1215)),
 # hari 3
 ('n1','sw_6112.MOV',0.0,1.8),
 ('tamat','vid8_v567.mp4',2.2,3.6),
 # Gunung Jerai
 ('peta_jerai','peta_jerai.mp4',0,5.0),
 ('jerai','d3_466575.mp4',26.0,3.0),
 ('van','d3_466575.mp4',44.0,3.0),
 ('ikut','d3_466617.mp4',9.8,3.0),
 ('sebelas','d3_466617.mp4',83.4,2.0),
 ('lipat','d3_466678.mp4',64.0,2.8),
 ('drebar','d3_466786.mp4',0.2,2.2),
 ('atas3','d3_466812.mp4',20.6,2.4),
 ('lebat','d3_466871.mp4',28.0,3.95),
 ('catwalk','d3_466871.mp4',63.4,5.4),
 ('juara','d3_466871.mp4',70.6,4.0),
 ('pokok','d3_466907.mp4',1.0,1.8),
 ('skyview','d3_466931.mp4',37.6,2.6),
 ('taknampak','d3_466931.mp4',0.2,4.0),
 ('kabus','d3_466931.mp4',46.0,3.4),
 ('kabus2','d3_466958.mp4',10.4,2.4),
 ('bunga','d3_466974.mp4',0.6,2.0),
 ('redup','d3_466989.mp4',0.6,1.6),
 ('rumah','d3_467007.mp4',7.42,2.2),
 ('straw','d3_467042.mp4',15.2,2.6,(0, 0, 1536, 864)),
 ('dino','d3_467078.mp4',0.3,2.3),
 ('puncak','d3_467078.mp4',18.0,3.0),
 ('tiang','d3_467211.mp4',4.6,2.6),
 ('jungle','d3_467226.mp4',1.6,2.2),
 ('akhir','d3_467244.mp4',3.0,3.8),
 ('peta_tamat','peta_tamat.mp4',0,8.6),
]
AUD={**{k:(k+'.wav',0) for k in PETA},'kitanaik':('vid7_IMG_5912.MOV',5.3),'tujuh':('d2_465122.mp4',0.0),'subuh2':('d2_465209.mp4',42.0),'subuh3':('d2_465209.mp4',49.2),'udang':('d2_465209.mp4',89.2),
     'haihai':('d1_2254.mp4',15.13),'bas':('bas_low.mp4',3.0),'tingkap':('tingkap_low.mp4',2.0),'n1':('vid8_IMG_5943.MOV',3.5),'wai':('wa27_002035.mp4',3.82),'beruang':('dji_c1.mp4',19.1),'penonton':('dji_c1.mp4',21.9),'balik':('dji_c1.mp4',24.1)}   # the song runs on under the three bear shots
GAIN={'driver':-3,'hijau':-3,'lovep':-2,'balik2':-2,'gerak':-2,'lidah':-1,'parking':7,'biru':6,'semua':7,'tangga':5,'baloi':5,'pelangi':6,'turun2':3,'air':10,'jerai':8,'van':9,'atas3':10,'catwalk':10,'juara':6,'pokok':18,'lipat':-2,'skyview':9,'taknampak':6,'kabus':10,'kabus2':9,'bunga':6,'redup':16,'rumah':10,'straw':8,'dino':7,'tiang':7,'jungle':12,'akhir':10,'ada':8,'try':4,'lama':4,'hasil':5,'selfie':4,'toreh':2,'kulit':2,'tunggu':12,'pandang':10,'peace':5,'geng':8,'payung':10,'jeti':10,'m1':8,'masuk':4,'ramai':7,'best':3,'bising':5,'m6':3,'lambai':-3,'haihai':-3,'hilang':-2,'haluan':-5,'intai':-4,'laju':-5,'wai':-2,'mula':-2}      # dB: people talking come forward, wind and engines go back
TURN={}
EKOR={'*':.22,'lidah':.3,'baloi':.4,'wai':.3,'bunga':.3,'peta_hook':.1}      # seconds a shot's own sound runs on under the next one, so that no word is chopped
MUZIK={'peta_hook':('muzik/963.mp3',.4),'peta_sarapan':('muzik/1072.mp3',.3),'peta_getah':('muzik/795.mp3',1.3),'peta_tasik':('muzik/529.mp3',0),'peta_kuala':('muzik/23.mp3',0),'peta_wai':('muzik/840.mp3',0),
 'peta_warna':('muzik/839.mp3',0),'peta_sawah':('muzik/812.mp3',1.9),'peta_jeti':('muzik/13.mp3',.3),'peta_pasar':('muzik/808.mp3',3.9),'peta_jerai':('muzik/801.mp3',26.9)}      # mixkit.co, Stock Music Free License: a new song for every place, the last one ends with the film
MUZIK_DIAM=('lovep','beruang','penonton','cuba','rehat','balik')      # the place's own song is playing here
HENTI={'haihai':1.22,'apam':2.28,'pandang':2.45,'intip':2.08,'tujuh':7.88,'henti':2.66,'turunlah':8.0}      # sound fades here: a new sentence starts just before the cut
def captions(T):
    G=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,col=c)              # Gloock: titles and punch lines
    I=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,font='pen',col=c)   # Inter: small lines and what people say
    def jam(k,when,name,y=110):                                    # vlog stamp: real recording time + place
        a,b=T[k]; I(when,164,y,42,a+.05,b,YEL); G(name,160,y+62,130,a+.2,b)
    def q(k,s,x=164,y=110,z=70,d=.1,e=None):                       # what someone says, word for word
        a,b=T[k]; I(('' if s[0]=='>' else '"')+s.strip('<>')+('' if s[-1]=='<' else '"'),x,y,z,a+d,e and a+e or b)      # 'text<' goes on in the next line, '>text' ends it
    q('sempadan','Sekarang kita berada di<',y=790,z=64,d=.4); a,b=T['sempadan']; G('sempadan Thailand"',160,862,100,a+1.2,b,YEL)
    q('nara','iaitu di Narathiwat,',y=880,z=68,d=1.35,e=2.5); q('nara','tak silap saya',y=880,z=68,d=2.55)
    a,b=T['tajuk'];  I('Silap. Ni',168,110,64,a+.05,b); G('Memori Perlis',160,190,210,a+.5,b,YEL); I('3 hari, 1 malam atas bas',168,430,60,a+1.2,b)
    jam('mula','10:54 MALAM','Bertolak')
    q('lambai','Lambai-lambai semua, eh!',y=890)
    a,b=T['sengih']; I('Semangat dia lain macam',164,890,64,a+.05,b)
    q('hilang','Anak hilang!',z=76); q('haihai','Hai, hai semua ya!',z=72)
    jam('bas','HARI 1  /  7:47 PAGI','Dah nampak sawah')
    a,b=T['tingkap']; I('Ada yang jaga jalan',164,110,64,a+.1,b)
    jam('lauk','9:16 PAGI  /  SARAPAN','Nurmz Selera Kampung',780)
    a,b=T['peace']; I('Beratur pun sempat posing',164,110,64,a+.1,b)
    q('pandang','Oh, tak pandang...',z=72)
    a,b=T['sikit'];  I('Kenyang. Tak nak gerak dah.',164,890,64,a+.1,b)
    jam('m1','9:55 PAGI','Kebun getah')
    q('atas','Boleh sampai atas?',d=0.05,e=1.7); q('atas','Boleh sampai atas.',x=1080,d=1.8)
    q('sekali','Oh, dia sekali je lah?',d=.1,e=1.5); q('sekali','Sekali je tarik.',d=1.55)
    q('nipis','Tebal tak boleh',d=.8,e=1.9,y=890); q('nipis','Nipis, nipis!',d=1.95,y=880)
    a,b=T['titik'];  I('Hasil:',1262,700,60,a+.1,b); G('Setitik.',1258,785,150,a+.4,b,YEL)
    jam('misi','TENGAH HARI','Timah Tasoh')
    q('misi','Ok guys, kita akan<',y=790,d=.1); q('misi','>cari ikan!',y=875,z=90,d=1.8)
    q('sorok','Ikan ni duduk tempat tersorok',y=890,e=4.6); q('sorok','tempat yang sunyi, sorok',y=890,d=4.7)
    q('tengok','So kita tengok lah...',y=890,z=64,d=.1,e=1.35); q('tengok','kumpau tak kumpau!',y=880,z=80,d=1.4)
    a,b=T['kumpau']; r=G('masih KUMPAU',160,110,150,a+.3,b,YEL); emo('\U0001F923',r+30,115,150,a+.9,b)
    jam('geng','2:21 PETANG','Naik bot')
    a,b=T['payung']; I('Payung je yang tak panas',164,890,64,a+.1,b)
    a,b=T['haluan']; I('Ni bukan wallpaper, ni betul',164,110,64,a+.1,b)
    a,b=T['intai'];  I('Dia tengah fikir masa depan',164,110,64,a+.1,b)
    q('masuk','Ni dah tekan lah',d=.1,e=2.2); q('masuk','Patutnya tekan stop je',d=2.3,e=3.8); q('masuk','Haa, center. Masuk, masuk!',d=3.9,e=5.6); a,b=T['masuk']; I('Satu gambar je. Last.',164,110,68,a+5.8,b)
    a,b=T['ramai'];  G('Tak last pun.',160,110,140,a+.1,b,YEL)
    a,b=T['best'];   I('"Lambat pulak yang belakang tu"',164,110,68,a+.2,a+2.7); I('"Best tak tadi?"',164,110,68,a+2.8,a+3.95); I('"Best. Dia bawa',164,110,68,a+4.0,b); G('slow je lah."',160,205,125,a+4.4,b)
    a,b=T['mana'];   q('mana','Selamat datang ke...',y=880,z=72,d=0.05,e=1.92); q('mana','...apa nama tempat ni?',y=880,z=72,d=1.97,e=4.82); G('Kuala Perlis!',160,865,110,a+4.87,b,YEL)
    a,b=T['sunset'];  I('Datang nak tengok laut',164,110,64,a+.1,b); G('Laut dah balik.',160,200,140,a+1.0,b,YEL)
    q('siluet','Tak siluet ke?',d=.1,e=1.6); q('siluet','Takde siluet ni.',x=1000,d=1.65)
    jam('cakap','HARI 2  /  PAGI','Kampung Wai',780)
    q('sampai','Ok, dah sampai sawah!')
    q('thai','Ok guys, ni Thailand eh',y=880,d=.5)
    q('pagar','Saya tengok ada pagar di sana',y=880,d=.4)
    q('tulisan','ada tulisan Narathiwat tu',d=.5); a,b=T['tulisan']; G('Dia masih yakin.',160,850,120,a+2.0,b,YEL)
    a,b=T['wai'];    q('wai','Kita di mana?',z=72,d=0.24,e=1.54); G('"KAMPUNG WAI!!"',330,825,160,a+1.64,b,YEL)
    jam('m8','11:06 PAGI','Rumah warna-warni')
    jam('m6','12:52 TENGAH HARI','Sawah')
    q('cepat','Cepat! Kita kena gerak,<',y=790,d=.4); q('cepat','>kereta lalu!',y=880,z=84,d=1.6)
    a,b=T['lari'];   G('LARI ANAK',900,840,150,a+.2,b,YEL)
    q('henti','Eh, berhenti!',z=90,d=.55)
    a,b=T['naik'];   G('Terus tumpang.',160,110,150,a+.1,b,YEL)
    q('tiba','Okey dah. Sampai!',z=76,d=.5)
    jam('jeti','HARI 2  /  TENGAH HARI','Bot. Lagi.')
    q('tunggu','Muka-muka penat<',y=100,d=2.4); q('tunggu','>menunggu bot',y=185,d=3.5)
    a,b=T['batu'];   I('Dapat bot, terus hilang penat',164,110,68,a+.1,b)
    a,b=T['laju'];   I('Yang ni',164,110,60,a+.1,b); G('tak slow.',160,190,130,a+.5,b,YEL)
    a,b=T['selamat'];G('Selamat.',1240,350,115,a+.3,b,YEL); I('Semua ada.',1244,480,60,a+.8,b)
    jam('m10','9:27 MALAM','Makan. Lagi.',760)
    jam('n1','HARI 3  /  11:53 PAGI','Sawah last')
    a,b=T['beruang']; I('Beruang dah bagi habis...',164,890,64,a+.1,b)
    a,b=T['penonton']; I('Penonton:',164,770,60,a+.1,b); G('tak terkesan.',160,845,120,a+.5,b,YEL)
    a,b=T['balik']; G('Ok, beruang balik dulu',160,850,110,a+.1,b)
    a,b=T['tamat']; I('Perlis dah.',164,110,64,a+.1,b); G('Next kita pergi mana?',160,200,130,a+.7,b,YEL)
    # v5: conversations put back in
    q('apam','Ini apa?',y=790,z=68,d=.5,e=1.25); a,b=T['apam']; G('Apam. RM2 je!',160,830,130,a+1.3,b,YEL)
    q('bayar','Kita bayar dulu...',y=110,d=2.9)
    q('suap','Makan dulu, makan dulu',y=890,d=1.0)
    a,b=T['sedap']; G('"Nah, sedap!"',160,850,120,a+.3,b,YEL)
    a,b=T['senyap']; I('Dapat makanan, terus senyap',164,890,64,a+.1,b)
    q('berlari','Jangan berlari, jangan berlari!',y=890,d=.9)
    q('pakcik','Pakcik, tengah hari pun boleh toreh getah?',y=890,z=62,d=.1,e=2.05); q('pakcik','Boleh.',y=880,z=80,d=2.1,e=3.05); q('pakcik','Oh, dari pagi sampai tengah hari boleh?',y=890,z=62,d=3.1)
    q('try','Pakcik, boleh tak nak try?',y=890,d=.1,e=2.7); a,b=T['try']; G('"Boleh!"',160,850,130,a+2.8,b,YEL)
    q('lama','Nak try?',y=890,d=0.7,e=2.4); q('lama','Ni dah lama nak try',y=890,d=2.5)
    q('baik','Wah, baik baik baik!',y=880,z=76,d=.1,e=2.2); q('baik','Tebal sangat tu!',y=890,d=2.3)
    q('toreh','So kita toreh sampai habis lah?',y=890,d=0.05)
    q('kulit','Nanti kulitnya tumbuh balik?',y=890,d=.1,e=2.3); q('kulit','Haa, dia tumbuh balik',y=890,d=2.9)
    q('hasil','Wah, banyak getah dah menitik',y=110,d=.7,e=3.9); a,b=T['hasil']; G('"Hasil getah saya!"',160,850,120,a+4.1,b,YEL)
    q('bass','Peacock bass!',y=110,z=84,d=0.05,e=1.8); q('bass','Peacock bass dekat Timah Tasoh',y=110,z=66,d=1.85)
    q('pulau','Mana pulau?',x=1080,y=110,d=.1,e=1.4); q('pulau','Oh, pulau tu sana',x=1080,y=110,d=1.5)
    q('selfie','Sini, sini, sini!',d=.1,e=1.1); q('selfie','Kepala habis kacau!',z=80,d=1.15,e=2.2); q('selfie','Haa, gitu!',z=80,d=2.25)
    q('jalan','Jalan, jalan, jalan!',y=880,z=76,d=.5)
    q('kat','Ni kat mana?',d=.2,e=2.1); q('kat','Kat mana, kat mana?',d=2.2)
    q('jangan','Jangan masuk!',z=84,d=.3)
    q('bg','Background Thailand',y=110,d=0.45)
    q('kitanaik','Kita tak naik ke?',d=.2,e=2.3); q('kitanaik','Ha, nak naik bot ke?',d=2.5,e=3.7)
    q('kosong','Sana kosong',z=90,d=3.6)
    q('pulak','Kita nak lalu lah',y=890,d=.2,e=1.5); q('pulak','Boleh pulak ada kereta lalu',y=890,z=74,d=2.65)
    q('ada','Ada kereta?',y=890,d=.2,e=1.8); q('ada','Kita kena gerak lah',y=890,d=1.9)
    q('keluar','Masukkan kereta, masukkan kereta',y=890,d=0.35,e=2.1); q('keluar','Habis tu, dia nak keluar',y=890,d=2.25,e=4.95); q('keluar','Masukkan buat apa, dia nak keluar!',y=890,d=5.25)
    q('signboard','Sampai nampak signboard tu...',y=110,d=.1)
    q('cukup','Dah cukup!',z=84,d=1.1)
    # v6: DJI day 2 and day 3
    def i(k,t,x=164,y=890,z=64,d=.1,e=None): a,b=T[k]; I(t,x,y,z,a+d,e and a+e or b)
    def g(k,t,x=160,y=850,z=120,d=.4,e=None): a,b=T[k]; G(t,x,y,z,a+d,e and a+e or b,YEL)
    i('choley','Kenderaan rasmi hari ni:',y=770,z=60); g('choley','Choley!',y=845,z=140)
    q('grup','Ikutlah grup, ikut grup ya!',y=890,d=.3)
    i('lidah','Yang ni paling ready'); i('ungu','Satu choley, satu kampung'); i('driver','Driver kita steady'); i('hijau','Jumpa kat depan!')
    i('kuromi','Ikut Kuromi.',y=110); g('kuromi','Jangan sesat.',y=195,d=.8)
    i('nombor','Nombor 3 nak lalu'); g('potong','Eh, kena potong!',d=.3)
    i('babai','Lambai macam artis',e=3.0); q('babai','Bye!',y=880,z=84,d=3.1); i('intip','Ada yang mengintip')
    i('sungai','Yang ni tak payah cakap banyak',y=110); g('emas','Luasnya sawah ni.',y=110,d=.3)
    i('parking','Parking penuh'); g('biru','Demi satu gambar.',d=.3); i('tenung','Dia dah nampak Thailand'); i('semua','Cuba cari kau kat mana',y=110,z=68)
    i('gerak','Ok, gerak!',y=110)
    g('jerung','Eh, ada JERUNG!',y=110,z=140,d=1.0); i('terowong','Jerung tadi keluar dari sini'); i('penuh','Yang ni dah penuh. Tunggu next.')
    q('tujuh','Dalam Kampung Warna-Warni ni,<',y=790,d=.1,e=3.9); q('tujuh','>dia ada tujuh kampung',y=880,z=76,d=1.8,e=3.9); q('tujuh','Ni kampung yang pertama, Kampung Tengah',y=890,z=66,d=4.0,e=6.0); q('tujuh','Oh, dia tujuh kampung?',y=890,d=6.05,e=7.2); q('tujuh','Ya.',y=880,z=84,d=7.25)
    i('sempat','Sempat lagi posing')
    q('nelayan','Sini kampung nelayan tau',y=890,d=.9,e=3.8); q('nelayan','Banyak nelayan',y=890,d=3.9,e=5.8); q('nelayan','Sebab tu rumah tertutup, banyak',y=890,d=5.9,e=7.9); a,b=T['nelayan']; G('"Semua pi laut!"',160,850,120,a+8.0,b,YEL)
    q('subuh','Biasa turun laut berapa hari?',y=890,d=.1); q('subuh2','Sebelum subuh pun dah keluar',y=890,d=.1,e=2.8); q('subuh2','Kadang ada yang pukul 3 pagi<',y=790,d=2.9); q('subuh2','>dah keluar',y=880,z=76,d=4.4)
    q('subuh3','Balik petang, dalam pukul 2',y=890,d=.2,e=2.6); q('subuh3','3 petang dah balik lah',y=890,d=2.7)
    q('dua','Ok, ni kita masuk kampung yang kedua',y=890,z=66,d=.1,e=2.3); q('dua','Oh, sambung?',y=890,d=2.4,e=3.5); q('dua','Haa, bersambung!',y=890,d=3.6)
    q('udang','Cucur udang tak buka lagi',y=105,d=.1,e=1.3); q('udang','Mana?',y=105,d=1.4); q('udang2','Oh, ni lah, yang ni!',y=890,d=.1,e=2.7); g('udang2','"Tak buka lagi."',d=2.8)
    q('turunlah','Ok, selamat datang ke jambatan!',y=890,d=.2,e=2.8); q('turunlah','Sini boleh turun, bergambar semua',y=890,d=3.4,e=6.1); q('turunlah','Saya tunggu dalam 5 ke 10 minit',y=890,d=6.2)
    g('artis','No comment.',d=.7)
    q('abang','Sekarang kita ada dekat<',y=790,d=1.4,e=4.2); q('abang','>Kampung Warna-Warni ni',y=880,z=76,d=2.5,e=4.2); q('abang','Kita masuk ke sana',y=890,d=4.3)
    q('putra','Naik atas apa ni?',y=745,d=.1,e=2.0); q('putra','Naik atas.',y=745,d=2.1,e=3.8); q('putra','Yalah, ambil gambar kat tu',y=745,d=4.0)
    i('tangga','Ingat jambatan.',y=770,z=60); g('tangga','Rupanya tangga.',d=.9)
    q('larat','Dia tak ikut?',y=890,d=.2,e=1.2); q('larat','Tak.',y=880,z=84,d=1.3,e=2.2); q('larat','Dia rehat, dia tak larat',y=890,d=4.0)
    g('baloi','Berbaloi.',y=110,z=150); i('turun2','Turun lagi laju'); q('ketiga','Kita sampai checkpoint yang ketiga',y=890,z=66,d=.2)
    i('angsa','Yang tak sabar tunggu bot:',y=110,z=60); g('angsa','naik angsa.',y=190,d=.8)
    jam('terapung','HARI 2','Pasar Terapung',780); i('air','Ok, memang terapung.'); i('lovep','Tuan rumah sambut kita')
    i('cuba','Cuba sekali lagi...'); g('rehat','Dua-dua penat.')
    jam('jerai','HARI 3  /  TERLAJAK','Gunung Jerai',780); q('van','Muka-muka<',y=100,z=58,d=.2); q('van','>penat<',y=175,z=58,d=.6); q('van','>menunggu van',y=250,z=58,d=1.1)
    i('ikut','Van depan, tunggu kami!'); g('sebelas','11 km lagi.',d=.2); a,b=T['lipat']; r=I('Perut dah nyanyi pulakk',164,110,64,a+.1,b); emo('\U0001FAE0',r+20,92,80,a+.5,b); g('drebar','Abang van relaks je.',d=.2); i('atas3','Sampai atas!')
    q('lebat','Lebat ke kat atas?',y=890,d=1.8,e=2.75); g('lebat','"Alamak."',d=2.8)
    i('catwalk','Jalan biasa pun macam',y=770,z=60); g('catwalk','catwalk.',d=.8); g('juara','Juara.',y=820,d=1.6,z=150)
    i('skyview','Skyview. Tempat tengok view.'); q('taknampak','Tak nampak pun,<',y=110,d=.2); q('taknampak','>tak nampak!',y=195,z=84,d=1.6)
    i('kabus','Datang nak tengok view',y=110); g('kabus','View pun dah balik.',y=200,z=140,d=1.1)
    i('bunga','Bunga je yang nampak'); i('rumah','Rumah pun malu-malu'); i('straw','Strawberry pun ada'); g('dino','Dinosaur pun ada.',d=.3)
    g('puncak','Sampai puncak!',y=105,d=.5); i('tiang','Satu tiang, semua arah')
    i('akhir','Perlis dah. Jerai dah.',y=110)
    # v8: the map
    a,b=T['peta_hook']; I('Cuba teka',164,110,64,a+.1,a+2.35); G('kita kat mana?',160,190,150,a+.45,a+2.35,YEL)
    a,b=T['peta_jeti']; I('Patah balik. Nak naik bot.',164,110,64,a+1.0,b-1.0)
    a,b=T['peta_jerai']; I('Terlajak sikit...',164,110,64,a+1.0,b-1.0)
    q('kitanaik','Dia naik dari sana ke?',d=3.8)
    a,b=T['peta_tamat']; r=I('Perlis - Kedah',164,110,64,a+4.7,b); emo('\u2705',r+20,96,70,a+5.0,b); r=G('Next, mahu mana gaiss?',160,200,122,a+5.3,b,YEL); emo('\U0001FAE3',r+24,184,122,a+5.9,b)
