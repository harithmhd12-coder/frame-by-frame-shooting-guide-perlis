SHOTS=[
 ('kejar','v799.mp4',8.0,3.2),
 ('choley','v768.mp4',16.8,2.2),
 ('tajuk','v746.mp4',7.2,3.2),
 ('driver','v768.mp4',5.2,2.4),
 ('cermin','v783.mp4',17.2,2.6),
 ('vip','v746.mp4',12.8,2.6),
 ('pose','v746.mp4',16.3,3.4),
 ('geng','v768.mp4',12.0,3.4),
 ('jalan','v934.mp4',11.0,2.6),
 ('potong','v955.mp4',10.6,2.2),
 ('sawah','v783.mp4',1.0,3.0),
 ('jambatan','v911.mp4',2.4,2.2),
 ('kagum','v902.mp4',3.0,2.4),
 ('cakap','vn2.mp4',5.8,2.3),
 ('sampai','vn2.mp4',14.9,2.3),
 ('thai','vn2.mp4',19.0,2.4),
 ('sempadan','vn2.mp4',26.7,2.4),
 ('nara','vn2.mp4',30.0,3.0),
 ('pagar','vn2.mp4',33.0,2.4),
 ('tulisan','vn2.mp4',35.4,3.4),
 ('masuk','vn2.mp4',44.3,1.9),
 ('g1','vn2.mp4',47.2,1.8),
 ('g2','vn2.mp4',50.6,1.3),
 ('g3','vn2.mp4',53.0,1.3),
 ('istana','IMG_5881.MOV',2.0,3.0),
 ('terusan','v989.mp4',1.2,4.6),
 ('lubang','IMG_5911.MOV',0.5,3.4),
 ('tebing','IMG_n1.MOV',0.1,2.0),
 ('zoom','IMG_n1.MOV',2.2,2.0,(560,480,960,540)),
 ('sedondon','IMG_5917.png',None,2.6,(1512,2080,3024),('IMG_5922.MOV',1.0)),
 ('selfie','IMG_5915.png',None,1.6,(1674,1960,2700),('IMG_5922.MOV',3.6)),
 ('bot','IMG_5912.MOV',5.3,3.8),
 ('tamat','IMG_5927.png',None,3.2,(1600,1900,2700),('IMG_5922.MOV',6.0)),
]

EDGE=(160,95)
def captions(T):
    a,b=T['kejar'];  tx('Kenapa benda ni',175,95,150,a+.1,b); tx('KEJAR kami?!',175,255,200,a+.5,b,col=YEL); arrow((1480,300),(1400,600),(900,640),a+1.0,b)
    a,b=T['choley']; tx('Relaks...',175,95,120,a+.05,b); tx('ni CHOLEY!',175,775,210,a+.45,b,col=YEL)
    a,b=T['tajuk'];  tx('Pusing',640,95,130,a+.1,b); tx('KAMPUNG WAI',640,225,220,a+.35,b,col=YEL); tx('naik choley',1160,455,110,a+1.0,b,font='pen')
    a,b=T['driver']; tx('Abang driver:',175,95,140,a+.1,b); tx('serius, jangan main',175,255,140,a+.6,b,col=YEL)
    a,b=T['cermin']; tx('tengok cermin...',175,710,115,a+.1,b); x=tx('MASIH SERIUS',175,835,130,a+.8,b,col=YEL); emo('🤣',x+25,805,130,a+1.2,b)
    a,b=T['vip'];    tx('Penumpang VIP',515,95,116,a+.3,b)
    a,b=T['pose'];   tx('Tukang POSE',175,95,145,a+.1,b)
    a,b=T['geng'];   tx('Geng sebelah:',1215,95,110,a+.1,b); tx('senyum sikit...',175,812,130,a+1.0,b,col=YEL)
    a,b=T['jalan'];  tx('JALAN BESAR',925,95,155,a+.1,b); tx('pun kami redah',925,265,130,a+.6,b,col=YEL)
    a,b=T['potong']; x=tx('kena potong pulak',175,95,150,a+.1,b); emo('😭',x+20,85,150,a+.8,b)
    a,b=T['sawah'];  tx('Takpe, slow slow',890,95,130,a+.1,b); tx('boleh layan VIEW',890,235,150,a+.7,b,col=YEL)
    a,b=T['jambatan']; tx('Naik JAMBATAN',175,95,170,a+.1,b)
    a,b=T['kagum'];  tx('VIP pun terpegun',600,95,150,a+.1,b)
    a,b=T['cakap'];  tx('Reporter',175,95,140,a+.1,b); tx('bertugas...',175,245,140,a+.4,b,col=YEL); q('"Cakap, cakap!"',165,845,130,a+1.3,b)
    a,b=T['sampai']; q('"Ok, dah sampai SAWAH!"',165,95,125,a+.1,b)
    a,b=T['thai'];   q('"Ok guys, ni THAILAND eh"',165,95,140,a+.5,b)
    a,b=T['sempadan']; q('"Sekarang kita berada di',165,95,82,a+.4,b); q('SEMPADAN THAILAND"',165,190,82,a+1.2,b)
    a,b=T['nara'];   q('"iaitu di NARATHIWAT,',330,755,130,a+.8,b); q('tak silap saya"',560,866,120,a+2.0,b)
    a,b=T['pagar'];  q('"Saya tengok ada PAGAR di sana"',200,845,120,a+.4,b)
    a,b=T['tulisan']; q('"ada tulisan Narathiwat tu"',540,95,115,a+.5,b); tx('PADAHAL PERLIS',570,235,180,a+2.0,b,col=YEL); emo('🤣',370,245,150,a+2.4,b)
    a,b=T['masuk'];  q('"...jangan masuk!"',165,95,140,a+.2,b)
    a=T['g1'][0]; b=T['g3'][1]; tx('Geng konvoi:',175,685,122,a+.1,b); tx('sporting habis',175,825,122,a+.8,b,col=YEL)
    a,b=T['istana']; tx('Eh jap...',1180,95,130,a+.1,b); tx('bukit ke ISTANA?',760,800,160,a+.8,b); arrow((1240,770),(1200,560),(960,500),a+1.5,b)
    a,b=T['terusan']; tx('Last stop:',930,95,120,a+.2,b); tx('TERUSAN',930,225,220,a+.7,b,col=YEL)
    a,b=T['lubang']; tx('nampak lubang tu?',175,95,125,a+.1,b); tx('TEROWONG',1118,95,170,a+1.2,b,col=YEL); tx('765 meter bawah bukit',965,290,96,a+1.6,b,font='pen'); arrow((1560,430),(1500,580),(1140,560),a+2.0,b)
    a,b=T['tebing']; tx('Tu kat tebing tu...',175,95,140,a+.05,b); tx('PETIK apa tu?',175,255,170,a+.6,b,col=YEL); arrow((1300,440),(1290,620),(1080,720),a+.9,b)
    a,b=T['zoom'];   tx('daun je pun...',175,95,130,a+.1,b); x=tx('bincang LAMA',175,240,155,a+.6,b,col=YEL); emo('🤣',x+30,235,140,a+1.0,b)
    a,b=T['sedondon']; x=tx('baju pun',1270,95,105,a+.1,b); tx('SEDONDON',1255,235,140,a+.5,b,col=YEL); emo('🫶🏻',x+10,84,125,a+.9,b)
    a,b=T['selfie']; tx('selfie: WAJIB',175,95,150,a+.05,b)
    a,b=T['bot'];    q('"Kita tak naik ke?"',165,95,150,a+.2,b); q('"Ha, nak naik BOT ke?"',612,846,140,a+2.4,b)
    a,b=T['tamat'];  tx('CHOLEY pun',175,560,150,a+.1,b); x=tx('jadilah',175,720,190,a+.5,b,col=YEL); emo('✌',x+35,740,150,a+1.0,b)
