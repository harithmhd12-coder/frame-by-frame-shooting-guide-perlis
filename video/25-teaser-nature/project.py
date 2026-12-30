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
# Teaser about nature only: the places are the cast, and no people in the footage.
SIAP={'tn_'+k+'.mp4' for k in 'hook tasik kuala sawah jerai tamat'.split()}      # the bus on the map: made with peta/peta_n.py
# 133 beats at 132 bpm: a cut lands on the frame nearest to its beat
for k in ('rumput','jalan','hijau1','hijau2','hutan','akhir','bakau'): GRED_OPT.setdefault(k,{})['angkat_bayang']=9
def _b(n0,n): f=lambda q: round(q*60/132*30); return (f(n0+n)-f(n0))/30
_L=[ # name, file, start, beats, crop
 ('peta_hook','tn_hook.mp4',0,10),
 ('awan','d1_1445.mp4',98.6,4),
 ('rumput','vid8_v100.mp4',0.2,2),
 ('padi','vid8_IMG_5944.MOV',0.2,2),
 ('peta_tasik','tn_tasik.mp4',0,8),
 ('haluan','d1_1445.mp4',74.0,4),
 ('pantai','vid4_IMG_5771.MOV',1.0,4),
 ('gunung','IMG_1404.MOV',12.4,4,P(1312)),
 ('peta_kuala','tn_kuala.mp4',0,8),
 ('sunset','vid5_v468.mp4',1.0,4),
 ('langit','vid5_IMG_5809.MOV',7.6,4),
 ('bakau','vid5_v519.mp4',0.2,4,(100,0,1440,810)),
 ('peta_sawah','tn_sawah.mp4',0,8),
 ('tari','vid8_IMG_6001.MOV',1.0,4),
 ('jalan','vid8_v112.mp4',2.2,4),
 ('luas','sw_6112.MOV',3.6,4),
 ('peta_jerai','tn_jerai.mp4',0,8),
 ('hutan','d3_466617.mp4',98.0,4),
 ('rumah','d3_467007.mp4',7.42,4),
 ('bunga','d3_466974.mp4',2.4,4),
 # four colours, four beats each
 ('hijau1','vid7_v783.mp4',2.2,2),
 ('hijau2','d3_466617.mp4',89.2,2,(0,0,1600,900)),
 ('biru1','vid4_t082.mp4',6.0,2),
 ('biru2','d1_1445.mp4',40.0,2),
 ('emas1','vid7_IMG_5863.MOV',1.0,2),
 ('emas2','vid7_IMG_5880.MOV',1.0,2,(0,40,1800,1012)),
 ('akhir','d3_467244.mp4',3.0,4),
 ('peta_tamat','tn_tamat.mp4',0,19),
]
SHOTS=[]; _n=0
for _s in _L: SHOTS.append(_s[:3]+(_b(_n,_s[3]),)+_s[4:]); _n+=_s[3]

PETA=[s[0][5:] for s in SHOTS if s[0].startswith('peta_')]
AUD={**{'peta_'+k:('tn_'+k+'.wav',0) for k in PETA},      # people are chatting in some clips: the sound of the same place without them
 'haluan':('d1_1445.mp4',41.5),'pantai':('vid4_t082.mp4',.1),'biru1':('vid4_t096.mp4',10.3),'jalan':('sw_0790.MOV',2.2),'luas':('vid8_IMG_6007.MOV',3.0),
 'rumah':('d3_467007.mp4',None),'bunga':('d3_466974.mp4',1.1),'akhir':('d3_467244.mp4',None),'hijau2':('d3_467042.mp4',3.0)}
GAIN={'driver':-3,'hijau':-3,'lovep':-2,'balik2':-2,'gerak':-2,'lidah':-1,'parking':7,'biru':6,'semua':7,'tangga':5,'baloi':5,'pelangi':6,'turun2':3,'air':10,'jerai':8,'van':9,'atas3':10,'catwalk':10,'juara':6,'pokok':18,'lipat':-2,'skyview':9,'taknampak':6,'kabus':10,'kabus2':9,'bunga':6,'redup':16,'rumah':10,'straw':8,'dino':7,'tiang':7,'jungle':12,'akhir':10,'ada':8,'try':4,'lama':4,'hasil':5,'selfie':4,'toreh':2,'kulit':2,'tunggu':12,'pandang':10,'peace':5,'geng':8,'payung':10,'jeti':10,'m1':8,'masuk':4,'ramai':7,'best':3,'bising':5,'m6':3,'lambai':-3,'haihai':-3,'hilang':-2,'haluan':-5,'intai':-4,'laju':-5,'wai':-2,'mula':-2,'jerung':-4,'potong':-3,'sunset':-3}
GAIN.update(jalan=12,pantai=3,biru1=2,luas=1,hijau2=9)
TURN={}
EKOR={'*':.12,'peta_hook':.1}
MUZIK={'peta_hook':('muzik/795.mp3',34.096)}      # "Far From Home", mixkit.co, Stock Music Free License: the last chord rings out with the last picture
MUZIK_OPT={'vad':False,'buka':3,'cakap':-13,'latar':-5}
def captions(T):
    G=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,col=c)              # Gloock: big lines
    I=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,font='pen',col=c)   # Inter: small lines
    a,b=T['peta_hook']; G('Orang rehat dulu.',160,110,150,a+.05,a+3.2,YEL)
    G('Giliran alam berlakon.',160,110,150,T['awan'][0],T['padi'][1],YEL)
    for k,s,w in (('haluan','Pelakon utama','Awan.'),('sunset','Lampu','Matahari.'),('tari','Penari latar','Padi.'),('rumah','Kesan khas','Kabus.'),('bunga','Model sambilan','Bunga.')):
        a,b=T[k]; I(s,164,110,60,a+.03,b); G(w,160,180,170,a+.25,b,YEL)
    for s,k0,k1 in (('Hijau.','hijau1','hijau2'),('Biru.','biru1','biru2'),('Emas.','emas1','emas2'),('Merah.','akhir','akhir')): G(s,160,780,190,T[k0][0]+.03,T[k1][1],YEL)
    a,b=T['peta_tamat']; I('Alam dah ready.',164,130,80,a+3.6,b); G('Korang bila lagi?',160,235,180,a+4.3,b,YEL)
