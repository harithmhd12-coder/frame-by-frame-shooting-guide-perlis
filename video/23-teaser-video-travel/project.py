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
# Teaser for a client who wants a travel film. 132 beats of a 120 bpm song: every cut is on a beat (0.5 s).
PETA='hook mula tasik kuala wai tamat'.split()                      # the bus on the map: made with peta/peta_t.py
SIAP={'tz_'+k+'.mp4' for k in PETA}
SHOTS=[
 ('peta_hook','tz_hook.mp4',0,5.0),
 ('laju','IMG_1624.MOV',16.2,1.5),
 ('jerung','d2_464994.mp4',6.6,1.5),
 ('selamat','IMG_8358.MOV',5.6,1.0,(0, 1450, 2160, 1215)),
 ('peta_mula','tz_mula.mp4',0,4.5),
 ('mula','d1_2254.mp4',0.4,2.5),
 ('peta_tasik','tz_tasik.mp4',0,4.0),
 ('haluan','d1_1445.mp4',62.0,2.0),
 ('wall','d1_1445.mp4',96.5,1.5),
 ('ramai','d1_1421.mp4',22.8,1.5),
 ('peta_kuala','tz_kuala.mp4',0,4.5),
 ('mana','vid5_v424.mp4',20.08,7.0),
 ('sunset','vid5_v392.mp4',31.3,2.0),
 ('peta_wai','tz_wai.mp4',0,4.0),
 ('choley','d2_463184.mp4',4.2,1.5),
 ('kuromi','d2_463294.mp4',24.2,1.5),
 ('babai','d2_463379.mp4',25.6,2.0),
 ('potong','d2_463356.mp4',0.6,1.5),
 # 2 + 1 + 1 beats, four times
 ('bas','d1_0747.mp4',3.0,1.0),
 ('lauk','d1_0916.mp4',0.4,0.5),
 ('titik','perlis_temp_676458.mp4',7.6,0.5),
 ('baloi','d2_465649.mp4',148.6,1.0),
 ('pelangi','d2_466092.mp4',10.2,0.5),
 ('angsa','d2_466230.mp4',0.8,0.5),
 ('lari','vid8_v033.mp4',0.5,1.0,(288, 60, 1632, 918)),
 ('lovep','d2_466315.mp4',3.4,0.5),
 ('air','d2_466290.mp4',24.6,0.5),
 ('catwalk','d3_466871.mp4',64.6,1.0),
 ('bunga','d3_466974.mp4',1.0,0.5),
 ('kabus','d3_466931.mp4',47.0,0.5),
 ('peta_tamat','tz_tamat.mp4',0,9.0),
]
AUD={**{'peta_'+k:('tz_'+k+'.wav',0) for k in PETA},'bas':('bas_low.mp4',3.0)}
GAIN={'driver':-3,'hijau':-3,'lovep':-2,'balik2':-2,'gerak':-2,'lidah':-1,'parking':7,'biru':6,'semua':7,'tangga':5,'baloi':5,'pelangi':6,'turun2':3,'air':10,'jerai':8,'van':9,'atas3':10,'catwalk':10,'juara':6,'pokok':18,'lipat':-2,'skyview':9,'taknampak':6,'kabus':10,'kabus2':9,'bunga':6,'redup':16,'rumah':10,'straw':8,'dino':7,'tiang':7,'jungle':12,'akhir':10,'ada':8,'try':4,'lama':4,'hasil':5,'selfie':4,'toreh':2,'kulit':2,'tunggu':12,'pandang':10,'peace':5,'geng':8,'payung':10,'jeti':10,'m1':8,'masuk':4,'ramai':7,'best':3,'bising':5,'m6':3,'lambai':-3,'haihai':-3,'hilang':-2,'haluan':-5,'intai':-4,'laju':-5,'wai':-2,'mula':-2,'jerung':-4,'potong':-3,'sunset':-3}
TURN={}
EKOR={'*':.12,'mana':.25,'peta_hook':.1}
MUZIK={'peta_hook':('muzik/859.mp3',47.253)}      # "Under the Sun", mixkit.co, Stock Music Free License: its last note is the last beat of the film
MUZIK_OPT={'vad':False,'buka':3,'cakap':-13,'latar':-7}
def captions(T):
    G=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,col=c)              # Gloock: big lines
    I=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,font='pen',col=c)   # Inter: small lines and what people say
    def q(k,s,x=164,y=110,z=70,d=.1,e=None): a,b=T[k]; I('"'+s+'"',x,y,z,a+d,e and a+e or b)
    a,b=T['peta_hook']; G('Ni bukan game.',160,110,150,a+.05,a+3.6,YEL)
    a,b=T['laju'];      G('Ni video trip.',160,110,150,a+.0,T['jerung'][1],YEL)
    a,b=T['mula'];      I('10:54 MALAM',164,110,42,a+.05,b,YEL); G('Bertolak',160,172,130,a+.15,b)
    a,b=T['haluan'];    I('Ni pun bukan wallpaper',164,110,68,a+.1,b)
    q('mana','Selamat datang ke...',y=880,z=72,d=.05,e=1.92); q('mana','...apa nama tempat ni?',y=880,z=72,d=1.97,e=4.82); a,b=T['mana']; G('"Kuala Perlis!"',160,865,110,a+4.87,b,YEL)
    a,b=T['choley'];    G('Tukar bas: choley.',160,850,110,a+.05,b)
    a,b=T['babai'];     I('Lambai macam artis',164,890,68,a+.1,b)
    a,b=T['potong'];    G('Eh, kena potong!',160,850,120,a+.1,b,YEL)
    for s,k0,k1 in (('1 bas.','bas','titik'),('3 hari.','baloi','angsa'),('10 tempat.','lari','air'),('1 cerita.','catwalk','kabus')): G(s,160,800,190,T[k0][0]+.03,T[k1][1],YEL)
    a,b=T['peta_tamat']; I('Next trip,',164,130,80,a+4.0,b); G('jom jadikan cerita.',160,235,180,a+4.5,b,YEL)
