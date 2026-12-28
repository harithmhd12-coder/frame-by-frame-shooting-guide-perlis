import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = './'
SRC = D + 'src/'
SEG = D + 'seg/'
TXT = D + 'txt/'
os.makedirs(SEG, exist_ok=True); os.makedirs(TXT, exist_ok=True)
W, H, FPS = 1920, 1080, 30
FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'

TONE = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=100,format=gbrpf32le,"
        "zscale=p=bt709,tonemap=tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
GRADE = ("eq=saturation=0.86:contrast=1.04:gamma=0.98,"
         "curves=r='0/0.03 0.5/0.51 1/0.98':g='0/0.03 0.5/0.5 1/0.97':b='0/0.05 0.5/0.48 1/0.94',"
         "vignette=PI/5,noise=alls=5:allf=t")

# (file, start, end, speed, zoom)  speed 0.5 = half speed (60fps sources)
SHOTS = [
    ('5323', 1.0, 4.0, 0.5, 1.0),   # wide: family under the shelf
    ('5317', 3.0, 8.0, 1.0, 1.0),   # wide: mother and kittens asleep
    ('5325', 1.5, 6.5, 1.0, 1.0),   # close: mother asleep, fur foreground
    ('5319', 1.0, 4.0, 0.5, 1.0),   # close: mother's eye opens
    ('5321', 4.0, 9.0, 1.0, 1.06),  # low: kitten paws over mother's face
    ('5320', 9.0, 12.5, 0.5, 1.0),  # kittens' legs wriggling
    ('5322', 7.0, 10.0, 0.5, 1.0),  # nursing close-up
    ('5326', 10.0, 14.0, 1.0, 1.0), # tails, nursing
    ('5324', 7.0, 10.0, 0.5, 1.0),  # nursing
    ('5322', 14.0, 17.0, 0.5, 1.0), # mother's face, sleeping
    ('5323', 14.0, 18.0, 0.5, 1.0), # wide ending
]

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:]); raise SystemExit(1)

durs = []
for i, (f, a, b, sp, z) in enumerate(SHOTS):
    d = (b - a) / sp
    durs.append(d)
    zoom = f"scale={int(W*z)}:{int(H*z)},crop={W}:{H}," if z != 1.0 else ''
    vf = f"{TONE},setpts=PTS/{sp},fps={FPS},{zoom}scale={W}:{H},{GRADE},setsar=1"
    run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', f'{SRC}IMG_{f}.MOV', '-an',
         '-vf', vf, '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p',
         '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'{SEG}{i:02d}.mp4'])
    print('seg', i, f, round(d, 2))

starts = [sum(durs[:i]) for i in range(len(durs))]
TOTAL = sum(durs)

# ---------- typography cards ----------
def card(name, big, small, kicker=None):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    txt = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    fb = ImageFont.truetype(FB, 92)
    fs = ImageFont.truetype(FM, 34)
    fk = ImageFont.truetype(FM, 26)
    y = 150
    if kicker:
        w = d.textlength(kicker, font=fk)
        d.text(((W - w) / 2, y - 60), kicker, font=fk, fill=(240, 214, 140, 255))
    # tracked uppercase headline
    track = 3
    widths = [d.textlength(c, font=fb) for c in big]
    tw = sum(widths) + track * (len(big) - 1)
    x = (W - tw) / 2
    for c, cw in zip(big, widths):
        d.text((x, y), c, font=fb, fill=(255, 255, 255, 255))
        x += cw + track
    w = d.textlength(small, font=fs)
    d.text(((W - w) / 2, y + 122), small, font=fs, fill=(255, 255, 255, 235))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sh.putalpha(txt.split()[3].point(lambda v: int(v * 0.55)))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    im.alpha_composite(sh, (0, 3))
    im.alpha_composite(txt)
    im.save(TXT + name + '.png')

def tag(name, s):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FM, 22)
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, H - 70), s, font=f, fill=(240, 214, 140, 200))
    im.save(TXT + name + '.png')

card('t1', 'DI BAWAH RAK.', 'Ada rumah kecil yang tak siapa perasan.', kicker='Diari kucing · Minggu pertama')
card('t2', 'IBU.', 'Mata terpejam, tapi dia tetap berjaga.')
card('t3', 'KAKI KECIL.', 'Mata belum buka, dah tak reti duduk diam.')
card('t4', 'MAKAN DULU.', 'Berebut tempat, setiap kali.')
card('t5', 'RUMAH.', 'Bukan tentang tempatnya, tapi siapa di dalamnya.')
tag('tag', 'minggu 1')

# (png, start, end)
OV = [
    ('t1', starts[0] + 0.8, starts[1] - 0.2),
    ('t2', starts[2] + 0.5, starts[3] + 3.5),
    ('t3', starts[5] + 0.4, starts[6] - 0.3),
    ('t4', starts[6] + 0.5, starts[7] + 3.0),
    ('t5', starts[9] + 0.8, TOTAL - 1.2),
    ('tag', starts[1], starts[10]),
]

# ---------- assemble ----------
lst = SEG + 'list.txt'
open(lst, 'w').write(''.join(f"file '{SEG}{i:02d}.mp4'\n" for i in range(len(SHOTS))))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', SEG + 'cut.mp4'])

inputs = ['-i', SEG + 'cut.mp4']
fc = []
prev = '0:v'
fc.append(f"[0:v]fade=t=in:st=0:d=1.0,fade=t=out:st={TOTAL-1.5:.2f}:d=1.5[b0]")
prev = 'b0'
for k, (png, s, e) in enumerate(OV):
    inputs += ['-loop', '1', '-t', f'{e:.2f}', '-i', TXT + png + '.png']
    fd = 0.5 if png != 'tag' else 0.8
    fc.append(f"[{k+1}:v]format=rgba,fade=t=in:st={s:.2f}:d={fd}:alpha=1,fade=t=out:st={e-fd:.2f}:d={fd}:alpha=1[o{k}]")
    fc.append(f"[{prev}][o{k}]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[b{k+1}]")
    prev = f'b{k+1}'
out = './Kucing - Diari Minggu 1 (tanpa audio).mp4'
run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(fc), '-map', f'[{prev}]',
     '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
     '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', '-an', out])
print('total', round(TOTAL, 2), 'starts', [round(s, 2) for s in starts])
print(out)
