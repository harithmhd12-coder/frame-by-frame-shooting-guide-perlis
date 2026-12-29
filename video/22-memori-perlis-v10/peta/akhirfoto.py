import sys; sys.path.insert(0,__import__('os').environ.get('REPO','.')+'/skill/edit-video-storytelling/scripts')
import cv2,numpy as np,gred_alpen as G
S=__import__('os').environ.get('PETA_KERJA','kerja')+'/gambar/'; a=cv2.imread(S+'tamat0.png')[...,::-1]; M=G.ukur([cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA)])
x=a.reshape(-1,3)/255.; b=np.concatenate([G.gred(q,M,{'angkat_bayang':4}) for q in np.array_split(x,16)]).reshape(a.shape); b=(b*.6+a/255.*.4); cv2.imwrite(S+'tamat.png',(b[...,::-1].clip(0,1)*255).round().astype('u1'))
cv2.imwrite(S+'t.jpg',cv2.resize(np.vstack([a[...,::-1],cv2.imread(S+'tamat.png')]),(1280,1440),interpolation=cv2.INTER_AREA))
