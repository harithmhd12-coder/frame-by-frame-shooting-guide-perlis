import glob,os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageCms
import pillow_heif,io
pillow_heif.register_heif_opener()
D='./'
def go(f):
    b=os.path.basename(f)[:-5]; im=Image.open(f); ex=im.getexif(); dt=ex.get_ifd(0x8769).get(0x9003) or ex.get(306)
    icc=im.info.get('icc_profile'); im=ImageOps.exif_transpose(im).convert('RGB')
    if icc: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(icc)),ImageCms.createProfile('sRGB'),outputMode='RGB')
    im.save(D+'pic/'+b+'.png',compress_level=1); return b,im.size,dt,bool(icc)
with ProcessPoolExecutor(4) as ex: R=list(ex.map(go,sorted(glob.glob(D+'src/*.HEIC'))))
F=ImageFont.truetype('../../skill/edit-video-storytelling/assets/fonts/'+[x for x in os.listdir('../../skill/edit-video-storytelling/assets/fonts/') if x.endswith('.ttf')][0],44)
for p in range(2):
    S=Image.new('RGB',(2000,1500))
    for i,(b,s,dt,_) in enumerate(R[p*7:p*7+7]):
        im=Image.open(D+'pic/'+b+'.png'); im.thumbnail((490,740)); x,y=(i%4)*500,(i//4)*750; S.paste(im,(x,y)); ImageDraw.Draw(S).text((x+6,y+4),b[4:],font=F,fill='yellow',stroke_width=3,stroke_fill='black')
    S.save(D+f'sheets/pics{p}.jpg',quality=88)
for r in R: print(r)
