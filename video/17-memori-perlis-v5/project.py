EDGE=(150,95); PRINT=True
FONT={'big':'../../fonts/Gloock-Regular.ttf','pen':'../../fonts/Inter-SemiBold.ttf'}
GRED=True      # hijau alpine, skill poskad-hijau
LOG={'d1_2254.mp4','d1_0747.mp4','d1_0916.mp4','d1_0918.mp4'}      # rakaman DJI log: ditukar ke warna biasa dahulu
GRED_OPT={k:{'angkat_bayang':6} for k in ('mula','lambai','sengih','hilang','haihai','tingkap','lauk','peace','sikit','pandang','sekali')}
for k,v in (('peace',1.35),('pandang',1.35),('tingkap',1.25),('lauk',1.15),('sikit',1.15)): GRED_OPT[k]['terang']=v      # >1 = muka lebih cerah
GRED_OPT['atas']={'angkat_bayang':8}; GRED_OPT['sekali']={'angkat_bayang':8}; GRED_OPT['siluet']={'angkat_bayang':7,'baiki_kulit':.85}
GRED_OPT['keluar']={'kain_krim':True}
X='dji_export_20261226_125357_1798261051291_editor.mp4'
def P(y): return (0,y,2160,1215)
def H(y): return (0,y,1080,608)
Z=(200,215,960,540)
V9='old_vid9.mov'
SHOTS=[
 # cangkuk
 ('sempadan','vid7_vn2.mp4',26.7,2.4),
 ('nara','vid7_vn2.mp4',30.0,3.0),
 ('tajuk','vid8_IMG_5945.MOV',1.0,3.2),
 # malam bertolak
 ('mula','d1_2254.mp4',0.4,2.2),
 ('lambai','d1_2254.mp4',4.3,2.8),
 ('haihai','d1_2254.mp4',7.4,1.7),
 ('sengih','d1_2254.mp4',10.0,1.6),
 ('hilang','d1_2254.mp4',12.4,2.4),
 # hari 1
 ('bas','d1_0747.mp4',3.0,2.6),
 ('tingkap','d1_0747.mp4',23.0,2.4),
 ('lauk','d1_0916.mp4',0.0,2.4),
 ('peace','d1_0916.mp4',10.9,2.2),
 ('apam','vid3_a959.mp4',15.7,2.6),
 ('bayar','vid3_a959.mp4',24.3,4.5),
 ('pandang','d1_0918.mp4',1.0,2.6),
 ('suap','vid3_d004.mp4',34.0,3.6),
 ('sedap','vid3_d004.mp4',43.4,2.5),
 ('senyap','vid3_b982.mp4',0.2,2.2),
 ('berlari','d1_0916.mp4',28.9,3.2),
 ('kuah','vid3_b982.mp4',8.6,2.4),
 ('sikit','d1_0916.mp4',41.3,2.1),
 ('m1','perlis_IMG_5708.MOV',9.6,2.2),
 ('pakcik','perlis_temp_584336.mp4',8.4,5.3),
 ('atas','perlis_temp_685969.mp4',2.6,3.9),
 ('sekali','perlis_temp_685969.mp4',26.9,3.4),
 ('try','perlis_temp_584336.mp4',13.7,3.9),
 ('lama','perlis_temp_584336.mp4',19.4,4.0),
 ('baik','perlis_temp_584336.mp4',62.9,4.3),
 ('nipis','perlis_temp_584336.mp4',68.5,3.4),
 ('toreh','perlis_temp_584336.mp4',102.2,2.6),
 ('kulit','perlis_temp_584336.mp4',112.3,4.3),
 ('titik','perlis_temp_676458.mp4',7.4,2.0),
 ('hasil','perlis_IMG_5711.MOV',16.2,5.5),
 ('misi','vid4_t038.mp4',33.9,3.4),
 ('bass','vid4_t038.mp4',38.0,4.6),
 ('sorok','vid4_t038.mp4',43.8,6.1),
 ('tengok','vid4_t038.mp4',51.2,2.8),
 ('kumpau','vid4_t108.mp4',22.0,2.6),
 ('pulau','vid4_t162.mp4',68.5,4.7),
 ('geng','d1_1421.mp4',8.0,2.4),
 ('payung','d1_1421.mp4',20.2,2.2),
 ('haluan','d1_1445.mp4',62.0,2.4),
 ('intai','d1_1445.mp4',29.7,2.4),
 ('wall','d1_1445.mp4',96.5,2.4),
 ('masuk','d1_1433.mp4',0.1,8.4),
 ('ramai','d1_1421.mp4',22.6,2.2),
 ('selfie','wa25_150947.mp4',10.8,5.2),
 ('best','IMG_1417.MOV',7.4,5.6),
 ('jalan','vid5_v424.mp4',0.9,2.7),
 ('mana','vid5_v424.mp4',19.95,6.9),
 ('siluet','vid5_v424.mp4',36.7,3.3),
 ('sunset','vid5_v392.mp4',31.3,2.9),
 # hari 2
 ('cakap','vid7_vn2.mp4',5.8,2.3),
 ('sampai','vid7_vn2.mp4',14.9,2.3),
 ('bising','IMG_8490.MOV',12.9,2.2,P(1050)),
 ('thai','vid7_vn2.mp4',19.0,2.4,(96, 0, 1728, 972)),
 ('kat','vid7_vn2.mp4',23.0,3.2),
 ('pagar','vid7_vn2.mp4',33.0,2.4),
 ('tulisan','vid7_vn2.mp4',35.4,3.3),
 ('jangan','vid7_vn2.mp4',44.2,2.1),
 ('bg','vid7_vn2.mp4',58.8,2.6),
 ('wai','lv_0_20261226184401.mp4',3.7,4.4,H(440)),
 ('m8','IMG_8539.MOV',2.6,2.2,(0, 1250, 2160, 1215)),
 ('kitanaik','vid7_IMG_5912.MOV',5.3,3.8),
 ('m6','vid8_IMG_5944.MOV',0.4,2.6),
 ('seronok','vid8_v011.mp4',0.0,4.4),
 ('kosong','vid8_IMG_5947.MOV',17.0,5.4,(0,635,1080,608)),
 ('alam','vid8_v011.mp4',21.4,4.0,(440,330,1200,675)),
 ('pulak','vid8_v044.mp4',12.0,4.4),
 ('cepat','vid8_v044.mp4',32.7,3.3,Z),
 ('ada','vid8_v044.mp4',42.0,3.2,(330,290,704,396)),
 ('keluar','vid8_v044.mp4',50.6,6.6),
 ('lari','vid8_v033.mp4',0.05,2.9,(288, 60, 1632, 918)),
 ('henti',V9,18.6,2.8),
 ('naik',V9,30.0,2.0),
 ('signboard','vid8_v567.mp4',26.0,2.6),
 ('tiba','vid8_v567.mp4',32.8,2.4),
 ('jeti',X,34.6,2.2),
 ('tunggu',X,0.2,4.4),
 ('cukup','IMG_1584.MOV',5.6,3.2,P(1500)),
 ('batu','IMG_1617.MOV',1.6,3.4,(0, 1500, 2160, 1215)),
 ('laju','IMG_1624.MOV',16.2,2.4),
 ('selamat','IMG_8358.MOV',5.2,2.2,(0, 1450, 2160, 1215)),
 ('m10','IMG_8618.MOV',0.2,2.0,(0, 1200, 2160, 1215)),
 # hari 3
 ('n1','sw_6112.MOV',0.0,1.8),
 ('beruang','dji_c1.mp4',0.0,2.8,(0,470,1080,608)),
 ('penonton','dji_c1.mp4',8.0,2.2,(0,190,1080,608)),
 ('balik','dji_c1.mp4',20.0,2.0,(0,520,1080,608)),
 ('tamat','vid8_v567.mp4',2.2,3.6),
]
AUD={'haihai':('d1_2254.mp4',15.0),'bas':('bas_low.mp4',3.0),'tingkap':('tingkap_low.mp4',2.0),'n1':('vid8_IMG_5943.MOV',3.5),'wai':('wa27_002035.mp4',3.96),'beruang':('dji_c1.mp4',19.1),'penonton':('dji_c1.mp4',21.9),'balik':('dji_c1.mp4',24.1)}   # the song runs on under the three bear shots
GAIN={'ada':8,'try':4,'lama':4,'hasil':5,'selfie':4,'toreh':2,'kulit':2,'tunggu':12,'pandang':10,'peace':5,'geng':8,'payung':10,'jeti':10,'m1':8,'masuk':4,'ramai':7,'best':3,'bising':5,'m6':3,'m8':-10,'lambai':-3,'haihai':-3,'hilang':-2,'haluan':-5,'intai':-4,'laju':-5,'wai':-2,'mula':-2}      # dB: people talking come forward, wind and engines go back
TURN={}
def captions(T):
    G=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,col=c)              # Gloock: titles and punch lines
    I=lambda s,x,y,z,a,b,c=WHT: tx(s,x,y,z,a,b,font='pen',col=c)   # Inter: small lines and what people say
    def jam(k,when,name,y=110):                                    # vlog stamp: real recording time + place
        a,b=T[k]; I(when,164,y,42,a+.05,b,YEL); G(name,160,y+62,130,a+.2,b)
    def q(k,s,x=164,y=110,z=70,d=.1,e=None):                       # what someone says, word for word
        a,b=T[k]; I(('' if s[0]=='>' else '"')+s.strip('<>')+('' if s[-1]=='<' else '"'),x,y,z,a+d,e and a+e or b)      # 'text<' goes on in the next line, '>text' ends it
    q('sempadan','Sekarang kita berada di<',y=790,z=64,d=.4); a,b=T['sempadan']; G('sempadan Thailand"',160,862,100,a+1.2,b,YEL)
    q('nara','iaitu di Narathiwat,',y=880,z=68,d=.8,e=1.95); q('nara','tak silap saya',y=880,z=68,d=2.0)
    a,b=T['tajuk'];  I('Silap. Ni',168,110,64,a+.05,b); G('Memori Perlis',160,190,210,a+.5,b,YEL); I('3 hari, 1 malam atas bas',168,430,60,a+1.2,b)
    jam('mula','10:54 MALAM','Bertolak')
    q('lambai','Lambai-lambai semua, eh!',y=890)
    a,b=T['sengih']; I('Semangat dia lain macam',164,890,64,a+.05,b)
    q('hilang','Anak hilang!',z=76); q('haihai','Hai, hai semua ya!',z=72)
    jam('bas','HARI 1  /  7:47 PAGI','Dah nampak sawah')
    a,b=T['tingkap']; I('Ada yang jaga jalan',164,110,64,a+.1,b)
    jam('lauk','9:16 PAGI','Sarapan',780)
    a,b=T['peace']; I('Beratur pun sempat posing',164,110,64,a+.1,b)
    q('pandang','Oh, tak pandang...',z=72)
    a,b=T['sikit'];  I('Kenyang. Tak nak gerak dah.',164,890,64,a+.1,b)
    jam('m1','9:55 PAGI','Kebun getah')
    q('atas','Boleh sampai atas?',d=.3,e=2.0); q('atas','Boleh sampai atas.',x=1080,d=2.1)
    q('sekali','Oh, dia sekali je lah?',d=.1,e=1.5); q('sekali','Sekali je tarik.',d=1.55)
    q('nipis','Tebal tak boleh',d=.8,e=1.9,y=890); q('nipis','Nipis, nipis!',d=1.95,y=880)
    a,b=T['titik'];  I('Hasil:',1262,700,60,a+.1,b); G('Setitik.',1258,785,150,a+.4,b,YEL)
    jam('misi','TENGAH HARI','Tasik')
    q('misi','Ok guys, kita akan<',y=790,d=.1); q('misi','>cari ikan!',y=875,z=90,d=1.8)
    q('sorok','Ikan ni duduk tempat tersorok',y=890,e=3.7); q('sorok','tempat yang sunyi, sorok',y=890,d=3.8)
    q('tengok','So kita tengok lah...',y=890,z=64,d=.1,e=1.35); q('tengok','kumpau tak kumpau!',y=880,z=80,d=1.4)
    a,b=T['kumpau']; r=G('masih KUMPAU',160,110,150,a+.3,b,YEL); emo('\U0001F923',r+30,115,150,a+.9,b)
    jam('geng','2:21 PETANG','Naik bot')
    a,b=T['payung']; I('Payung je yang tak panas',164,890,64,a+.1,b)
    a,b=T['haluan']; I('Ni bukan wallpaper, ni betul',164,110,64,a+.1,b)
    a,b=T['intai'];  I('Dia tengah fikir masa depan',164,110,64,a+.1,b)
    q('masuk','Ni dah tekan lah',d=.1,e=2.2); q('masuk','Patutnya tekan stop je',d=2.3,e=3.8); q('masuk','Haa, center. Masuk, masuk!',d=3.9,e=5.6); a,b=T['masuk']; I('Satu gambar je. Last.',164,110,68,a+5.8,b)
    a,b=T['ramai'];  G('Tak last pun.',160,110,140,a+.1,b,YEL)
    a,b=T['best'];   I('"Lambat pulak yang belakang tu"',164,110,68,a+.2,a+2.7); I('"Best tak tadi?"',164,110,68,a+2.8,a+3.95); I('"Best. Dia bawa',164,110,68,a+4.0,b); G('slow je lah."',160,205,125,a+4.4,b)
    a,b=T['mana'];   q('mana','Selamat datang ke...',y=880,z=72,d=.1,e=2.05); q('mana','...apa nama tempat ni?',y=880,z=72,d=2.1,e=4.95); G('Kuala Perlis!',160,865,110,a+5.0,b,YEL)
    a,b=T['sunset'];  I('Datang nak tengok laut',164,110,64,a+.1,b); G('Laut dah balik.',160,200,140,a+1.0,b,YEL)
    q('siluet','Tak siluet ke?',d=.1,e=1.6); q('siluet','Takde siluet ni.',x=1000,d=1.65)
    jam('cakap','HARI 2  /  PAGI','Kampung Wai',780)
    q('sampai','Ok, dah sampai sawah!')
    q('thai','Ok guys, ni Thailand eh',y=880,d=.5)
    q('pagar','Saya tengok ada pagar di sana',y=880,d=.4)
    q('tulisan','ada tulisan Narathiwat tu',d=.5); a,b=T['tulisan']; G('Dia masih yakin.',160,850,120,a+2.0,b,YEL)
    a,b=T['wai'];    q('wai','Kita di mana?',z=72,d=.1,e=1.4); G('"KAMPUNG WAI!!"',330,825,160,a+1.5,b,YEL)
    jam('m8','11:06 PAGI','Rumah warna-warni')
    jam('m6','12:52 TENGAH HARI','Sawah')
    q('cepat','Cepat! Kita kena gerak,<',y=790,d=.4); q('cepat','>kereta lalu!',y=880,z=84,d=1.6)
    a,b=T['lari'];   G('LARI ANAK',900,840,150,a+.2,b,YEL)
    q('henti','Eh, berhenti!',z=90,d=.55)
    a,b=T['naik'];   G('Terus tumpang.',160,110,150,a+.1,b,YEL)
    q('tiba','Okey dah. Sampai!',z=76,d=.5)
    jam('jeti','HARI 2  /  TENGAH HARI','Bot. Lagi.')
    q('tunggu','Muka-muka penat<',y=100,d=.2); q('tunggu','>menunggu bot',y=185,d=1.6)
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
    q('suap','Makan dulu, makan dulu',y=890,d=1.2)
    a,b=T['sedap']; G('"Nah, sedap!"',160,850,120,a+.3,b,YEL)
    a,b=T['senyap']; I('Dapat makanan, terus senyap',164,890,64,a+.1,b)
    q('berlari','Jangan berlari, jangan berlari!',y=890,d=.9)
    q('pakcik','Pakcik, tengah hari pun boleh toreh getah?',y=890,z=62,d=.1,e=2.05); q('pakcik','Boleh.',y=880,z=80,d=2.1,e=3.05); q('pakcik','Oh, dari pagi sampai tengah hari boleh?',y=890,z=62,d=3.1)
    q('try','Pakcik, boleh tak nak try?',y=890,d=.1,e=2.7); a,b=T['try']; G('"Boleh!"',160,850,130,a+2.8,b,YEL)
    q('lama','Nak try?',y=890,d=.2,e=1.9); q('lama','Ni dah lama nak try',y=890,d=2.0)
    q('baik','Wah, baik baik baik!',y=880,z=76,d=.1,e=2.2); q('baik','Tebal sangat tu!',y=890,d=2.3)
    q('toreh','So kita toreh sampai habis lah?',y=890,d=.2)
    q('kulit','Nanti kulitnya tumbuh balik?',y=890,d=.1,e=2.3); q('kulit','Haa, dia tumbuh balik',y=890,d=2.9)
    q('hasil','Wah, banyak getah dah menitik',y=110,d=.7,e=3.9); a,b=T['hasil']; G('"Hasil getah saya!"',160,850,120,a+4.1,b,YEL)
    q('bass','Peacock bass!',y=110,z=84,d=.1,e=1.9); q('bass','Peacock bass dekat Timah Tasoh',y=110,z=66,d=1.95)
    q('pulau','Mana pulau?',x=1080,y=110,d=.1,e=1.4); q('pulau','Oh, pulau tu sana',x=1080,y=110,d=1.5)
    q('selfie','Sini, sini, sini!',d=.1,e=1.1); q('selfie','Kepala habis kacau!',z=80,d=1.15,e=2.2); q('selfie','Haa, gitu!',z=80,d=2.25)
    q('jalan','Jalan, jalan, jalan!',y=880,z=76,d=.5)
    q('kat','Ni kat mana?',d=.2,e=2.1); q('kat','Kat mana, kat mana?',d=2.2)
    q('jangan','Jangan masuk!',z=84,d=.3)
    q('bg','Background Thailand',y=110,d=.2)
    q('kitanaik','Kita tak naik ke?',d=.2,e=2.3); q('kitanaik','Ha, nak naik bot ke?',d=2.5)
    q('seronok','Seronok pergi sawah kat Perlis',y=890,d=.1)
    q('kosong','Sana kosong',z=90,d=3.6)
    q('pulak','Kita nak lalu lah',y=890,d=.2,e=1.5); q('pulak','Boleh pulak ada kereta lalu',y=890,z=74,d=2.65)
    q('ada','Ada kereta?',y=890,d=.2,e=1.8); q('ada','Kita kena gerak lah',y=890,d=1.9)
    q('keluar','Masuk dengan kereta',y=890,d=.1,e=1.9); q('keluar','Habis tu, dia nak keluar',y=890,d=2.1,e=4.8); q('keluar','Masukkan buat apa, dia nak keluar!',y=890,d=5.1)
    q('signboard','Sampai nampak signboard tu...',y=110,d=.1)
    q('cukup','Dah cukup!',z=84,d=.6)
