# One video = this file. Times are in seconds, places are pixels on a 1920x1080 frame (0,0 = top left).

# (name, clip in src/, start, length)                         a normal shot
# (name, clip, start, length, (x, y, width, height))          only part of the picture: zoom in, or make a tall clip fill 16:9
#                                                             tall 1080x1920 clip -> (0, y, 1080, 608)
# (name, photo, None, length, (centre x, centre y, width))    a photo; give it sound in AUD
SHOTS=[
 ('hook','A.mp4',1.0,4.0),
 ('tajuk','B.MOV',0.0,2.8),
 ('cakap','C.MOV',3.3,2.0,(0,745,1080,608)),
 ('tamat','A.mp4',9.0,2.4),
]
# Keep the picture, take the sound from somewhere else: shot name -> (file in src/, start)
AUD={}
# Clip that lies on its side: file -> 'transpose=1' (or 2)
TURN={}

# tx = handwriting, q = spoken line, emo = emoji. The last two numbers are when it appears and disappears.
# tx and q give back their right edge: put the emoji there, so it never sits on the words.
def captions(T):
    a,b=T['hook'];  tx('JANGAN jalan kaki',330,60,220,a+.1,a+2.2,col=YEL); tx('kat sawah ni',620,320,170,a+.6,a+2.2)
    x=tx('sebab JAUH GILA',230,60,220,a+2.3,b,col=YEL); emo('😭',x+40,50,180,a+2.8,b)
    a,b=T['tajuk']; tx('TUMPANG KERETA',150,50,240,a+.1,b,col=YEL); tx('kat tengah sawah',560,310,140,a+.7,b)
    a,b=T['cakap']; q('"Hai, kita kat Kuala Perlis"',60,30,105,a+.1,b)
    a,b=T['tamat']; tx('Esok naik MOTOR',60,40,130,a+.1,b,col=YEL)
