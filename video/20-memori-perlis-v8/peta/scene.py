# python scene.py map out.png WIDTH SAMPLES [x0 x1 y0 y1]   |  bus outdir i0 i1  |  cloud outdir
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import bpy,math,random,json,numpy as np
from mathutils import Vector,Matrix
from geo import *; import mdl; from mdl import *
S=__import__('os').environ.get('PETA_KERJA','kerja')+'/'; mode=sys.argv[1]; EL=math.radians(52)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03
sc.render.threads_mode='FIXED'; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.50,.62,.80,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
l=bpy.data.lights.new('sun','SUN'); l.energy=4.6; l.angle=math.radians(2.2); l.color=(1,.80,.56); so=bpy.data.objects.new('sun',l); sc.collection.objects.link(so); so.rotation_euler=(math.radians(50),0,math.radians(-52))
D=150; T=Vector((16,10.15,0)); c=bpy.data.cameras.new('c'); c.angle=2*math.atan(19.2/D); c.clip_end=400; cam=bpy.data.objects.new('cam',c); sc.collection.objects.link(cam); sc.camera=cam
cam.location=T+D*Vector((0,-math.cos(EL),math.sin(EL))); cam.rotation_euler=(math.pi/2-EL,0,0); sc.render.image_settings.file_format='PNG'
def render(p): sc.render.filepath=p; bpy.ops.render.render(write_still=True)
if mode=='bus':
    out,i0,i1=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); sc.render.film_transparent=True; cy.samples=16; sc.render.threads=2
    o=put(bus(),(16,10.15,0)); g=B(); g.box((16,10.15,-.01),(6,6,.02),C('floor',150,140,100,var=0)); f=put(g.mesh('floor'),(0,0,0)); f.is_shadow_catcher=True
    c.angle=2*math.atan(.95/D); sc.render.resolution_x=sc.render.resolution_y=480; sc.render.image_settings.color_mode='RGBA'
    for i in range(i0,i1): o.rotation_euler=(0,0,math.radians(i*3)); render(f'{out}/{i:03d}.png')
    sys.exit()
if mode=='cloud':
    sc.render.film_transparent=True; cy.samples=48; sc.render.resolution_x=1100; sc.render.resolution_y=620; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.exposure=.75; c.angle=2*math.atan(2.3/D); wh=C('cotton',250,248,244,rough=1,bump=1,var=0)
    for k in range(4):
        b=B(); q=random.Random(k+20); n=26
        for j in range(n): u=q.uniform(-1,1); b.ball((u*1.25,q.uniform(-.28,.28),.05+q.random()*.42*(1-u*u)),q.uniform(.22,.40)*(1-.45*u*u),wh,3,jit=.05,seed=j)
        o=put(b.mesh('cloud'),(16,10.15,0)); render(f'{sys.argv[2]}/c{k}.png'); bpy.data.objects.remove(o)
    sys.exit()
# ---- height lookup
Z=np.load(S+'z.npy'); Wt=np.load(S+'wat.npy'); M=np.load(S+'mask.npy'); gh,gw=Z.shape
def at(A,x,y): return float(A[min(gh-1,max(0,int((MH-y)/MH*gh))),min(gw-1,max(0,int(x/MW*gw)))])
hz=lambda x,y: at(Z,x,y)
# ---- table
b=B(); wd=mat('wood',(74,42,24),rough=.42,var=0); N=wd.node_tree.nodes; L=wd.node_tree.links; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.10,1.5,1); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.3; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=1.2
r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[0].color=(.022,.009,.004,1); r.color_ramp.elements[1].position=.72; r.color_ramp.elements[1].color=(.115,.050,.021,1); L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs['Vector']); L.new(n.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color'])
b.box((16,10,-.32),(90,70,.3),wd); put(b.mesh('table'),(0,0,0))
# ---- map sheet
nx,ny=(1200,750); X,Y=np.meshgrid(np.linspace(0,MW,nx),np.linspace(0,MH,ny)); iy=np.clip(((MH-Y)/MH*gh).astype(int),0,gh-1); ix=np.clip((X/MW*gw).astype(int),0,gw-1); zz=Z[iy,ix]+Wt[iy,ix]*(M[4][iy,ix]>1.0)
ex=np.minimum(X,MW-X); ey=np.minimum(Y,MH-Y); curl=lambda cx,cy,s,h: h*np.clip(1-np.hypot((X-cx),(Y-cy))/s,0,1)**2
zz=zz+curl(0,MH,3.2,1.5)+curl(MW,0,2.6,1.1)+curl(MW,MH,2.4,.7)+.10*np.clip(1-ex/.7,0,1)**2*np.sin(Y*.9)+.10*np.clip(1-ey/.6,0,1)**2*np.sin(X*.7+1)
me=bpy.data.meshes.new('map'); V=np.stack([X,Y,zz],-1).reshape(-1,3).astype('f4'); i=(np.arange((ny-1))[:,None]*nx+np.arange(nx-1)).ravel(); F=np.stack([i,i+1,i+1+nx,i+nx],-1).astype('i4')
me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update()
uv=me.uv_layers.new(); uv.data.foreach_set('uv',np.stack([X/MW,Y/MH],-1).reshape(-1,2)[F.ravel()].astype('f4').ravel())
m=bpy.data.materials.new('sheet'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; P=N['Principled BSDF']; im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(S+'tex.png'); im.interpolation='Cubic'; P.inputs['Roughness'].default_value=.62
ge=N.new('ShaderNodeNewGeometry'); sx=N.new('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Normal'],sx.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.62; mr.inputs['From Max'].default_value=.36; L.new(sx.outputs['Z'],mr.inputs[0])
nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3; nz.inputs['Detail'].default_value=8; L.new(ge.outputs['Position'],nz.inputs['Vector']); cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[0].color=(.13,.12,.10,1); cr.color_ramp.elements[1].position=.65; cr.color_ramp.elements[1].color=(.46,.42,.35,1); L.new(nz.outputs['Fac'],cr.inputs[0])
mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mr.outputs[0],mx.inputs['Factor']); L.new(im.outputs[0],mx.inputs['A']); L.new(cr.outputs[0],mx.inputs['B']); L.new(mx.outputs['Result'],P.inputs['Base Color'])
bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.06; L.new(nz.outputs['Fac'],bp.inputs['Height']); L.new(bp.outputs[0],P.inputs['Normal']); me.materials.append(m); put(me,(0,0,0))
# ---- props at each place
RND=random.Random(5); BOX=[]; clear=[]        # (x,y,r): no trees here
def P_(me,x,y,rz=0,s=1,dz=0): return put(me,(x,y,hz(x,y)+dz),math.radians(rz),s)
cols=[(236,92,72),(250,190,60),(70,166,190),(120,184,90),(236,130,160),(150,110,190),(250,244,228),(240,140,60)]; rf=[(60,96,150),(176,66,46),(70,120,96),(120,60,50),(220,160,60)]
def H(x,y,rz,w,r,st=False,s=1.25,**k): P_(house(cols[w] if isinstance(w,int) else w,rf[r],st,**k),x,y,rz,s); clear.append((x,y,.55*s))
def ppl(x,y,n,r=.35,s=1.15):
    for j in range(n): P_(person(cols[RND.randrange(8)],[(40,30,28),(240,236,226),(70,90,140),(190,90,110)][j%4]),x+RND.uniform(-r,r),y+RND.uniform(-r*.5,r*.5),RND.uniform(0,360),s)
x,y=LOC['mula']
H(x-1.5,y+.55,8,(244,196,92),0); H(x+1.35,y+.5,-10,(246,240,222),1); H(x-.75,y+1.55,0,(244,196,92),0); H(x+.75,y+1.65,-4,(214,226,214),0); H(x+2.0,y+1.6,12,(236,170,120),1); H(x-2.1,y+1.6,-6,(246,236,206),3); ppl(x-.3,y-.15,7); clear.append((x,y,1.1))
for dx in (-.65,.75):
    b=B(); b.cyl((0,0,.35),.014,.7,C('lampost',70,70,74,var=0),n=8); b.ball((.0,0,.72),.05,C('bulb',255,220,150,emit=4,var=0),2); P_(b.mesh('lamp'),x+dx,y-.45)
x,y=LOC['sarapan']; b=B(); bl=C('canopy',50,120,170,var=0); pw=C('trim',250,244,228,var=0); tb=C('table2',90,100,110,var=0); og=C('chair',240,110,40,var=0)
for i in (-1,0,1):
    for j in (-1,1): b.cyl((i*.9,j*.5,.35),.022,.7,pw,n=8)
b.roof((0,0,.70),1.95,1.15,.26,bl,over=.10)
for i in (-.6,0,.6):
    b.box((i,-.05,.17),(.34,.24,.02),tb); b.cyl((i,-.05,.08),.02,.16,tb,n=8)
    for s in (-1,1): b.box((i+s*.06,-.05+s*.21,.07),(.09,.09,.14),og,bev=.01)
P_(b.mesh('stall'),x-.2,y+.75,0,1.1); clear.append((x-.2,y+.6,1.6))
b=B(); b.cyl((0,0,.17),.17,.34,C('mug',250,250,244,rough=.25,var=0),.19,32); b.cyl((0,0,.335),.165,.012,C('teh',196,120,60,rough=.2,var=0),n=32)
for j in range(12): a=-math.pi/2+math.pi*j/11; b.ball((.20+.09*math.cos(a),0,.17+.10*math.sin(a)),.024,C('mug',250,250,244),1)
P_(b.mesh('mug'),x+1.35,y+.15,-30,1.5); clear.append((x+1.4,y+.1,.6))
b=B(); b.cyl((0,0,.02),.36,.035,C('plate',252,250,244,rough=.2,var=0),.42,40); b.ball((-.07,.03,.06),.19,C('rice',252,248,232,bump=.6,var=0),3,(1,1,.6),.03); b.ball((.17,.09,.06),.085,C('sambal',176,44,24,rough=.3,var=0),2,(1.2,.8,.5),.1); b.ball((.12,-.13,.06),.09,C('egg',252,250,240,var=0),2,(1,1,.4)); b.ball((.12,-.13,.095),.042,C('yolk',250,170,40,rough=.3,var=0),2,(1,1,.6))
for j in range(4): b.cyl((-.16+.05*j,-.2,.055),.036,.02,C('cuke',140,190,90,var=0),n=14)
P_(b.mesh('plate'),x-1.75,y+.25,10,1.25); clear.append((x-1.75,y+.2,.7)); ppl(x-.2,y+.05,6,.8)
x,y=LOC['getah']; rb=rubber()
for i in range(8):
    for j in range(4): P_(rb,x-1.7+i*.49+RND.uniform(-.03,.03),y-.35+j*.55,RND.uniform(-12,12),1.35)
clear.append((x,y+.3,2.4)); ppl(x-.4,y-.72,5,.6)
x,y=LOC['tasik']; rd=(214,54,44)
for dx,dy,a in ((-1.2,.55,20),(.55,.75,-18),(1.45,.2,160)): put(boat(rd,(250,190,60),rd),(x+dx,y+dy,-.03),math.radians(a),1.25); [put(person(cols[j+2]),(x+dx+(-.18+.16*j)*math.cos(math.radians(a)),y+dy+(-.18+.16*j)*math.sin(math.radians(a)),.08),0,.95) for j in range(3)]
b=B(); 
for j in range(7): b.box((0,-.6+j*.17,.06),(.42,.15,.03),C('jet%d'%(j%4),*[(70,166,190),(236,92,72),(250,190,60),(120,184,90)][j%4],var=0))
P_(b.mesh('jetty'),x+.15,y-.75,0,1.15,.02); clear.append((x,y-1.3,.9)); ppl(x+.5,y-1.65,6,.7)
b=B(); fs=C('fish',120,150,60,rough=.25,var=0); fy=C('fishb',236,206,110,rough=.25,var=0); bk=C('fbar',50,60,40,var=0)          # a peacock bass, jumping
b.ball((0,0,0),.26,fs,3,(1.45,.55,.8)); b.ball((.03,0,-.06),.24,fy,3,(1.38,.56,.66)); [b.box((-.12+.13*j,0,.05),(.035,.300-.03*abs(j-1),.22),bk,bev=.008) for j in range(3)]; b.poly([(-.32,0,0),(-.58,0,.22),(-.50,0,0),(-.58,0,-.2)],C('fin',236,130,60,var=0)); b.poly([(-.12,0,.18),(-.02,0,.34),(.12,0,.30),(.18,0,.15)],C('fin',236,130,60)); [b.ball((.24,s*.118,.05),.032,C('eye',20,20,20,rough=.1,var=0),2) for s in (-1,1)]
put(b.mesh('fish'),(x-.25,y+1.05,.42),math.radians(8),1.35,ry=-.65); b=B(); [b.ball((.30*math.cos(a),.18*math.sin(a),.03+.05*(j%2)),.05,C('foam',240,250,250,var=0),2) for j,a in enumerate(np.linspace(0,6.28,13))]; put(b.mesh('spl'),(x-.42,y+1.0,0))
x,y=LOC['kuala']
for dx,c1 in ((-1.2,2),(-.35,1),(.5,0),(1.3,4)):
    b=B(); a=C('k%d'%c1,*cols[c1],var=0); [b.cyl((i*.2,j*.15,.17),.012,.34,pw,n=6) for i in (-1,1) for j in (-1,1)]; b.box((0,0,.15),(.42,.3,.03),pw); b.roof((0,0,.34),.46,.36,.13,a,over=.05); P_(b.mesh('kiosk'),x+dx,y+.45,RND.uniform(-8,8),1.25); clear.append((x+dx,y+.45,.5))
ppl(x,y-.1,8,1.1); clear.append((x,y,1.0))
for bx,by,a,c1,c2,r_ in ((3.6,7.9,30,(60,130,170),(250,190,60),(240,240,230)),(2.6,5.2,-20,(214,54,44),(250,244,228),(70,166,190)),(3.4,12.6,75,(80,150,110),(250,190,60),None),(2.3,15.3,10,(236,130,60),(250,244,228),(60,96,150)),(4.4,3.0,200,(150,110,190),(250,244,228),None),(1.9,9.6,140,(250,190,60),(60,96,150),(214,54,44))): put(boat(c1,c2,r_),(bx,by,-.03),math.radians(a),1.55)
x,y=LOC['wai']
for i,(c1,c2) in enumerate((((150,80,170),(120,60,150)),((250,190,60),(236,150,40)),((236,92,72),(250,244,228)),((60,170,150),(40,130,120)),((236,130,160),(214,90,130)))): P_(choley(c1,c2),x-1.35+i*.72,y-.55+.10*(i%2),-14,1.35)
clear.append((x-.8,y-.3,.9)); clear.append((x+.8,y-.3,.9)); clear.append((x+1.6,y-.3,.6)); ppl(x-.1,y-.02,8,1.0)
b=B(); [b.cyl((s*.8,0,.35),.035,.7,C('arch',196,150,96,var=0),n=10) for s in (-1,1)]; b.box((0,0,.72),(1.85,.06,.24),C('arch',196,150,96),bev=.02); [b.roof((s*.8,0,.84),.24,.2,.1,C('archr',60,120,110,var=0)) for s in (-1,1)]; P_(b.mesh('arch'),x+.1,y+.42,0,1.1)
x,y=LOC['warna']
for i,(dx,dy,c1,r_) in enumerate(((-1.55,-.35,4,0),(-1.0,.42,2,1),(-.72,-.40,1,0),(-.15,.45,0,2),(.72,.42,3,4),(.98,-.34,5,1),(-1.95,.40,7,3),(1.5,.40,1,0))): H(x+dx,y+dy,RND.uniform(-9,9),c1,r_,True,1.2)
b=B(); R=[(226,50,50),(244,140,40),(250,210,60),(80,180,90),(50,120,200),(130,80,180)]; n=13
for j in range(n):
    u=j/(n-1); z=.10+.42*math.sin(math.pi*u); b.box((0,-.75+1.5*u,z),(.30,.15,.03),C('deck',200,150,100,var=0),rx=math.atan(.42*math.pi*math.cos(math.pi*u)/1.5)); [b.box((s*.16,-.75+1.5*u,z+.11),(.022,.085,.24),C('rb%d'%(j%6),*R[j%6],var=0)) for s in (-1,1)]
P_(b.mesh('bridge'),x+.35,10.72,0,1.25); clear.append((x+.35,10.7,1.0)); clear.append((x,y-.7,.8)); ppl(x-.2,y-.62,7,.9)
for bx,a in ((6.6,5),(7.4,-6),(9.35,10)): put(boat(cols[RND.randrange(5)],(250,244,228)),(bx,10.75+.25*math.sin(bx*1.4),-.03),math.radians(a),1.0)
x,y=LOC['sawah']; b=B(); [b.cyl((i*.22,j*.16,.16),.014,.32,C('stilt',110,80,56),n=6) for i in (-1,1) for j in (-1,1)]; b.box((0,0,.2),(.5,.38,.03),C('bench',196,150,96)); b.roof((0,0,.34),.56,.44,.2,C('thatch',190,150,90,bump=.8,var=0),over=.06); P_(b.mesh('pondok'),x-1.3,y+.35,12,1.35); ppl(x-.1,y-.72,5,.7)
b=B(); st=C('straw',226,184,90,bump=.8,var=0); b.cyl((0,0,.25),.016,.5,C('stilt',110,80,56),n=6); b.box((0,0,.34),(.36,.02,.02),C('stilt',110,80,56)); b.box((0,0,.32),(.15,.08,.18),C('kemeja',206,60,50,var=0),bev=.02); b.ball((0,0,.47),.065,st,2); b.cyl((0,0,.53),.13,.03,st,n=18); b.cyl((0,0,.57),.07,.08,st,.02,16); P_(b.mesh('scare'),x+.9,y+.55,0,1.5)
x,y=LOC['jeti']
b=B(); [b.box((-.8+j*.17,0,.10),(.15,.34,.03),C('bench',196,150,96)) for j in range(10)]; [b.cyl((-.8+j*.5,s*.15,.12),.022,.30,C('stilt',110,80,56),n=8) for j in range(4) for s in (-1,1)]; [b.cyl((-.55+.5*j,-.20,.14),.075,.035,C('tyre',36,34,36),axis='Y',n=18) for j in range(3)]; P_(b.mesh('jetty2'),x-.1,y+.12,0,1.2)
put(boat((70,90,110),(214,54,44)),(x-1.9,15.62,-.02),math.radians(172),1.3); put(boat((50,110,190),(250,190,60),(250,190,60)),(x+.55,15.60,-.02),math.radians(6),1.35); clear.append((x,y-.4,1.2)); ppl(x,y-.55,8,.8)
b=B(); wh=C('swan',252,252,250,rough=.35,var=0); b.ball((0,0,.09),.2,wh,3,(1.35,.8,.62)); [b.ball((.22+.05*math.sin(j*.5),0,.15+j*.05),.042-.001*j,wh,2) for j in range(8)]; b.ball((.27,0,.55),.055,wh,2,(1.3,1,1)); b.cyl((.36,0,.54),.022,.08,C('beak',240,130,40,var=0),.004,8,axis='X'); [b.ball((-.06,s*.15,.17),.13,C('wing',90,170,220,var=0),2,(1.3,.3,.7)) for s in (-1,1)]; put(b.mesh('swan'),(x-.75,15.62,-.02),math.radians(-150),1.15)
x,y=LOC['pasar']
for dx,dy,a,c1 in ((-.75,.45,8,(60,130,170)),(.15,.68,-6,(214,54,44)),(.85,.35,14,(80,150,110))):
    o=put(boat(c1,(250,244,228)),(x+dx,y+dy,-.03),math.radians(a),1.4); b=B(); b.roof((0,0,.30),.52,.34,.17,C('thatch',190,150,90),over=.04); [b.cyl((i*.2,j*.11,.20),.012,.24,C('stilt',110,80,56),n=6) for i in (-1,1) for j in (-1,1)]; put(b.mesh('th'),(x+dx,y+dy,-.03),math.radians(a),1.4)
b=B(); og2=C('bear',214,112,40,bump=.4,var=0); br=C('bear2',240,190,130,var=0); b.ball((0,0,.20),.15,og2,3,(1,.85,1.15)); b.ball((0,0,.43),.15,og2,3); [b.ball((s*.11,0,.55),.05,og2,2) for s in (-1,1)]; b.ball((0,-.12,.40),.06,br,2); b.ball((0,-.175,.42),.018,C('eye',20,20,20),1); [b.ball((s*.055,-.135,.47),.016,C('eye',20,20,20),1) for s in (-1,1)]; [b.ball((s*.08,0,.06),.07,og2,2,(1,1,1.1)) for s in (-1,1)]; b.ball((-.17,-.02,.24),.05,og2,2,(1,1,1.6)); b.ball((.20,-.02,.40),.05,og2,2,(1,1,1.7)); P_(b.mesh('bear'),x+1.45,y-.38,8,1.55); clear.append((x+1.45,y-.4,.5)); clear.append((x,y-.6,1.1)); ppl(x-.3,y-.65,6,.8)
x,y=LOC['jerai']
b=B(); [b.box((dx,dy,.10),(.26,.2,.2),C('w250',250,244,228,var=0),bev=.006) or b.roof((dx,dy,.20),.26,.2,.13,C('rj',176,66,46,var=0),over=.05) for dx,dy in ((-.35,0),(.1,-.12),(.42,.1))]; put(b.mesh('resort'),(20.85,5.05,hz(20.85,4.95)-.10),0,1.25); clear.append((20.85,4.8,.65))
b=B(); dg=C('dino',110,150,70,bump=.3,var=0); b.ball((0,0,.22),.15,dg,3,(1.5,.8,.9)); [b.ball((.17+.05*j,0,.28+.07*j),.075-.006*j,dg,2) for j in range(5)]; b.ball((.45,0,.60),.075,dg,2,(1.5,.9,.9)); [b.ball((-.2-.07*j,0,.20-.02*j),.085-.012*j,dg,2) for j in range(6)]; [b.cyl((i*.12,s*.07,.07),.035,.16,dg,n=10) for i in (-1,1) for s in (-1,1)]; P_(b.mesh('dino'),19.3,2.95,-25,1.35); clear.append((19.3,2.75,.8)); ppl(21.6,2.5,6,.6); clear.append((21.4,2.9,.9))
# ---- signs
ft=bpy.data.fonts.load(__import__('os').environ.get('REPO','.')+'/fonts/Gloock-Regular.ttf'); TX=C('ink',58,30,18,var=0); PB=C('ribbon',252,238,206,rough=.8,var=0); PD=C('ribbon2',206,60,46,rough=.7,var=0)
def sign(t,x,y,s=.46,red=False):
    cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.font=ft; cu.size=s; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.012; o=bpy.data.objects.new('t',cu); sc.collection.objects.link(o); bpy.context.view_layer.update(); wd=o.dimensions.x+.5*s/.46*.9; h=s*1.45
    a=math.pi/2-EL; z=hz(x,y)+.22+h/2*math.sin(a); R=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'X'); o.matrix_world=R@Matrix.Translation((0,.02,.045)); cu.materials.append(PB if red else TX)
    b=B(); b.box((0,0,0),(wd,h,.05),PD if red else PB,bev=.02); [b.poly([(q*wd/2,h*.36,-.03),(q*(wd/2+.30*s/.46),h*.36,-.05),(q*(wd/2+.17*s/.46),0-.03,-.05),(q*(wd/2+.30*s/.46),-h*.46,-.05),(q*wd/2,-h*.46,-.03)],PD) for q in (-1,1)]; o=put(b.mesh('sg'),(0,0,0)); o.matrix_world=R
    b=B(); [b.cyl((q*wd*.33,.1,-.12),.022,.5+hz(x,y)*0,C('stilt',110,80,56),n=8) for q in (-1,1)]; put(b.mesh('legs'),(x,y,z)); BOX.append((x,y,wd/2+.25)); [clear.append((x+q*wd,y-d,.55)) for q in (-.45,-.15,.15,.45) for d in (0,.45,.9,1.3)]
SG=dict(mula=('Bertolak',28.3,.98+.25),sarapan=('Sarapan',26.05,10.55),getah=('Kebun Getah',28.6,11.75),tasik=('Tasik Timah Tasoh',20.6,11.35),kuala=('Kuala Perlis',7.3,3.65),wai=('Kampung Wai',7.0,12.1),warna=('Rumah Warna-Warni',7.9,7.35),sawah=('Sawah',15.2,9.05-.15),jeti=('Jeti Bot',13.7,12.75),pasar=('Pasar Terapung',14.3,3.55),jerai=('Gunung Jerai',23.6,1.35))
for k,(t,x,y) in SG.items(): sign(t,x,y)
# ---- trees
TR=[tree(i) for i in range(4)]; PL=[palm(i) for i in range(3)]; q=np.random.default_rng(9)
rp=np.vstack([p[::6] for p in roads()]); cl=np.array(clear); kept=np.zeros((0,2)); cnt=0
den=cv2.resize(noise(250,400,30,4,21),(1600,1000))
for x,y in q.uniform((1,1),(31,19),(26000,2)):
    if at(M[0],x,y)<.35 or at(M[1],x,y)<.12 or at(M[3],x,y)>.05 or at(M[4],x,y)<1.25: continue
    z=hz(x,y); hill=z>.12
    if not hill and at(den,x,y)<q.uniform(-.10,.22): continue
    dx=np.abs(rp[:,0]-x); dy=rp[:,1]-y
    if (((dx/.42)**2+(dy/np.where(dy>0,.85,.45))**2)<1).any() or (np.hypot(cl[:,0]-x,(cl[:,1]-y)*np.where(cl[:,1]>y,.75,1.1))<cl[:,2]).any(): continue
    if len(kept) and (np.hypot(kept[:,0]-x,kept[:,1]-y)<(.20 if hill else .25)).any(): continue
    kept=np.vstack([kept,(x,y)]); s=q.uniform(.75,1.25); pm=(not hill) and (q.random()<(.45 if at(M[0],x,y)<1.6 else .08)); me_,an=(PL[cnt%3] if pm else TR[q.integers(4)]),q.uniform(0,6.3); cnt+=1
    if any(abs(x-bx)<bw and by-1.7<y<by+.12 for bx,by,bw in BOX): continue      # nothing in front of a sign
    put(me_,(x,y,z-.03),an,s*(1.15 if pm else 1)*(.85 if hill else 1.05))
print('trees',cnt)
# ---- things on the table
br_=C('brass',206,158,80,rough=.28,metal=1,var=0); b=B(); b.cyl((0,0,.18),1.35,.36,br_,n=64); b.cyl((0,0,.37),1.18,.03,C('face',246,236,212,rough=.4,var=0),n=64); b.poly([(0,.95,.42),(.12,0,.42),(-.12,0,.42)],C('needle',200,40,36,var=0)); b.poly([(0,-.95,.42),(-.12,0,.42),(.12,0,.42)],C('needle2',40,44,60,var=0)); b.cyl((0,0,.43),.09,.05,br_,n=20)
for j in range(24): a=j*math.pi/12; b.box((1.03*math.cos(a),1.03*math.sin(a),.39),(.16 if j%6==0 else .08,.03,.012),C('ink',58,30,18),rz=a)
b.cyl((1.52,0,.16),.17,.1,br_,n=20); put(b.mesh('compass'),(27.3,-2.0,-.17),math.radians(-24)); b=B(); b.cyl((0,0,.13),.13,5.2,C('pencil',226,160,50,var=0),axis='X',n=6,smooth=False); b.cyl((2.78,0,.13),.13,.4,C('pwood',226,190,140,var=0),.02,12,axis='X'); b.cyl((-2.7,0,.13),.135,.25,br_,axis='X'); put(b.mesh('pencil'),(7.0,-1.7,-.17),math.radians(7))
b=B(); b.cyl((0,0,.5),.5,7,C('roll',232,212,168,var=0),axis='X',n=40); b.cyl((0,0,.5),.52,.5,PD,axis='X',n=40); put(b.mesh('roll'),(3.8,22.6,-.17),math.radians(5))
if mode=='map':
    out,W,sp=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); sc.render.resolution_x=W; sc.render.resolution_y=W*9//16; cy.samples=sp; sc.render.threads=int(sys.argv[9]) if len(sys.argv)>9 else 3
    if len(sys.argv)>8: sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=map(float,sys.argv[5:9])
    render(out)
