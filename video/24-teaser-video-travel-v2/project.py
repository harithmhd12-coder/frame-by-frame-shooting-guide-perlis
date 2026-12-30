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
# Teaser for a client who wants a travel film. 128 beats of a 120 bpm song: every cut is on a beat (0.5 s).
PETA='hook mula tasik kuala wai tamat'.split()                      # the bus on the map: made with ../23-teaser-video-travel/peta/peta_t.py. Nobody's face is shown alone or close up
SIAP={'tz2_'+k+'.mp4' for k in PETA}
SHOTS=[
 ('peta_hook','tz2_hook.mp4',0,5.0),
 ('penuh','d2_465029.mp4',4.4,1.5),
 ('jerung','d2_464994.mp4',6.6,1.5),
 ('selamat','IMG_8358.MOV',5.6,1.0,(0, 1450, 2160, 1215)),
 ('peta_mula','tz2_mula.mp4',0,4.5),
 ('bas','d1_0747.mp4',3.0,2.5),
 ('peta_tasik','tz2_tasik.mp4',0,4.0),
 ('haluan','d1_1445.mp4',62.0,2.0),
 ('wall','d1_1445.mp4',96.5,1.5),
 ('ramai','d1_1421.mp4',22.8,1.5),
 ('peta_kuala','tz2_kuala.mp4',0,4.5),
 ('sunset','vid5_v392.mp4',31.3,2.5),
 ('subuh2','d2_465912.mp4',3.4,2.0),
 ('peta_wai','tz2_wai.mp4',0,4.0),
 ('kuromi','d2_463294.mp4',24.2,1.5),
 ('balik2','d2_463610.mp4',0.2,1.5),
 ('semua','d2_463573.mp4',0.6,2.0),
 ('kitanaik','d2_464937.mp4',0.0,4.0),
 # 4 beats, four times
 ('m1','perlis_IMG_5708.MOV',9.8,1.0),
 ('titik','perlis_temp_676458.mp4',7.6,0.5),
 ('emas','d2_463451.mp4',0.8,0.5),
 ('baloi','d2_465649.mp4',148.6,1.0),
 ('tangga','d2_465649.mp4',59.8,0.5),
 ('angsa','d2_466230.mp4',0.8,0.5),
 ('gerak','d2_463593.mp4',0.4,1.0),
 ('terapung','d2_466290.mp4',0.8,0.5),
 ('air','d2_466290.mp4',24.6,0.5),
 ('bunga','d3_466974.mp4',1.0,0.5),
 ('pokok','d3_466907.mp4',1.2,0.5),
 ('kabus2','d3_466958.mp4',10.8,1.0),
 ('peta_tamat','tz2_tamat.mp4',0,9.0),
]
AUD={**{'peta_'+k:('tz2_'+k+'.wav',0) for k in PETA},'bas':('bas_low.mp4',3.0),'kitanaik':('vid7_IMG_5912.MOV',5.3)}
GAIN={'driver':-3,'hijau':-3,'lovep':-2,'balik2':-2,'gerak':-2,'lidah':-1,'parking':7,'biru':6,'semua':7,'tangga':5,'baloi':5,'pelangi':6,'turun2':3,'air':10,'jerai':8,'van':9,'atas3':10,'catwalk':10,'juara':6,'pokok':18,'lipat':-2,'skyview':9,'taknampak':6,'kabus':10,'kabus2':9,'bunga':6,'redup':16,'rumah':10,'straw':8,'dino':7,'tiang':7,'jungle':12,'akhir':10,'ada':8,'try':4,'lama':4,'hasil':5,'selfie':4,'toreh':2,'kulit':2,'tunggu':12,'pandang':10,'peace':5,'geng':8,'payung':10,'jeti':10,'m1':8,'masuk':4,'ramai':7,'best':3,'bising':5,'m6':3,'lambai':-3,'haihai':-3,'hilang':-2,'haluan':-5,'intai':-4,'laju':-5,'wai':-2,'mula':-2,'jerung':-4,'potong':-3,'sunset':-3}
TURN={}
HENTI={'kitanaik':3.72}      # the next sentence starts here
EKOR={'*':.12,'kitanaik':0,'peta_hook':.1}
MUZIK={'peta_hook':('muzik/859.mp3',49.253)}      # "Under the Sun", mixkit.co, Stock Music Free License: its last note is the last beat of the film
MUZIK_OPT={'vad':False,'buka':3,'cakap':-13,'latar':-7}
def captions(T):
    G=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,col=c)              # Gloock: big lines
    I=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,font='pen',col=c)   # Inter: small lines and what people say
    def q(k,s,x=164,y=110,z=70,d=.1,e=None): a,b=T[k]; I('"'+s+'"',x,y,z,a+d,e and a+e or b)
    a,b=T['peta_hook']; G('Ni bukan game.',160,110,150,a+.05,a+3.6,YEL)
    a,b=T['penuh'];     G('Ni video trip.',160,110,150,a+.0,T['jerung'][1],YEL)
    a,b=T['bas'];       I('7:47 PAGI',164,110,42,a+.05,b,YEL); G('Dah nampak sawah',160,172,130,a+.15,b)
    a,b=T['haluan'];    I('Ni pun bukan wallpaper',164,110,68,a+.1,b)
    a,b=T['sunset'];    I('Datang nak tengok laut',164,110,68,a+.1,b); G('Laut dah balik.',160,200,140,a+.7,b,YEL)
    a,b=T['kuromi'];    G('Tukar bas: choley.',160,110,120,a+.05,T['balik2'][1],YEL)
    a,b=T['semua'];     G('Ramai pun boleh.',160,110,130,a+.1,b,YEL)
    q('kitanaik','Kita tak naik ke?',z=76,d=.2,e=2.3); q('kitanaik','Ha, nak naik bot ke?',z=76,d=2.4)
    for s,k0,k1 in (('1 bas.','m1','emas'),('3 hari.','baloi','angsa'),('10 tempat.','gerak','air'),('1 cerita.','bunga','kabus2')): G(s,160,800,190,T[k0][0]+.03,T[k1][1],YEL)
    a,b=T['peta_tamat']; I('Next trip,',164,130,80,a+4.0,b); G('jom jadikan cerita.',160,235,180,a+4.5,b,YEL)
