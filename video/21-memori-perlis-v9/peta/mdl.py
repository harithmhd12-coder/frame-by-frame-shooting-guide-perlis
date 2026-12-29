# little models, all built from boxes, cylinders and balls
import bpy,bmesh,math,random
from mathutils import Matrix,Vector
MATS={}
def mat(name,col,rough=.65,metal=0,emit=0,bump=.0,var=.12,alpha=None,sss=0):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']
    c=tuple((v/255)**2.2 for v in col)+(1,); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if var:                                    # every copy a slightly different shade, like hand-painted pieces
        o=N.new('ShaderNodeObjectInfo'); h=N.new('ShaderNodeHueSaturation'); r=N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=1-var*2; r.inputs['To Max'].default_value=1+var*1.6
        h.inputs['Color'].default_value=c; L.new(o.outputs['Random'],r.inputs['Value']); L.new(r.outputs[0],h.inputs['Value']); L.new(h.outputs[0],b.inputs['Base Color'])
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    if bump:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=14; n.inputs['Detail'].default_value=4; tc=N.new('ShaderNodeTexCoord'); p=N.new('ShaderNodeBump'); p.inputs['Strength'].default_value=bump; p.inputs['Distance'].default_value=.05
        L.new(tc.outputs['Object'],n.inputs['Vector']); L.new(n.outputs['Fac'],p.inputs['Height']); L.new(p.outputs[0],b.inputs['Normal'])
    MATS[name]=m; return m
class B:        # collects parts into one mesh
    def __init__(s): s.bm=bmesh.new(); s.m=[]
    def mi(s,m):
        if m not in s.m: s.m.append(m)
        return s.m.index(m)
    def _f(s,vs,m,M,smooth):
        bmesh.ops.transform(s.bm,matrix=M,verts=vs); k=s.mi(m)
        for f in {f for v in vs for f in v.link_faces}: f.material_index=k; f.smooth=smooth
    def box(s,c,d,m,rz=0,rx=0,ry=0,bev=.0):
        g=bmesh.ops.create_cube(s.bm,size=1)['verts']; bmesh.ops.scale(s.bm,vec=d,verts=g)
        if bev:
            e=list({e for v in g for e in v.link_edges}); r=bmesh.ops.bevel(s.bm,geom=e,offset=bev,segments=3,affect='EDGES',profile=.5); g=list({v for f in r['faces'] for v in f.verts}|{v for v in g if v.is_valid}); g=list(set(g)|{v for x in g for f in x.link_faces for v in f.verts})
        s._f(g,m,Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X'),bool(bev))
    def cyl(s,c,r,h,m,r2=None,n=20,axis='Z',rz=0,smooth=True):
        g=bmesh.ops.create_cone(s.bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)['verts']
        R={'Z':Matrix.Identity(4),'X':Matrix.Rotation(math.pi/2,4,'Y'),'Y':Matrix.Rotation(math.pi/2,4,'X')}[axis]; s._f(g,m,Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z')@R,smooth)
        for f in {f for v in g for f in v.link_faces}:
            if len(f.verts)>4: f.smooth=False
    def ball(s,c,r,m,sub=2,sc=(1,1,1),jit=0,seed=0):
        g=bmesh.ops.create_icosphere(s.bm,subdivisions=sub,radius=r)['verts']; q=random.Random(seed)
        if jit:
            for v in g: v.co*=1+q.uniform(-jit,jit)
        s._f(g,m,Matrix.Translation(c)@Matrix.Diagonal((*sc,1)),True)
    def poly(s,P,m,smooth=False): f=s.bm.faces.new([s.bm.verts.new(p) for p in P]); f.material_index=s.mi(m); f.smooth=smooth
    def roof(s,c,w,d,h,m,rz=0,over=.0):          # gable, ridge along x
        M=Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z'); a,b=w/2+over,d/2+over; V=[M@Vector(p) for p in ((-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-a,0,h),(a,0,h))]; t=.035
        for q in ((0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)): s.poly([V[i] for i in q],m)
    def mesh(s,n):
        me=bpy.data.meshes.new(n); s.bm.normal_update(); s.bm.to_mesh(me); s.bm.free()
        for m in s.m: me.materials.append(m)
        return me
def put(me,loc,rz=0,sc=1,name=None,rx=0,ry=0):
    o=bpy.data.objects.new(name or me.name,me); o.location=loc; o.rotation_euler=(rx,ry,rz); o.scale=(sc,)*3 if not hasattr(sc,'__len__') else sc; bpy.context.scene.collection.objects.link(o); return o
def C(n,*c,**k): return mat(n,c,**k)
def tree(i):
    b=B(); k=C('trunk',96,66,42); g=[C('leaf0',74,118,48,bump=.6,var=.2),C('leaf1',104,140,54,bump=.6,var=.2),C('leaf2',56,98,50,bump=.6,var=.2)][i%3]
    b.cyl((0,0,.12),.03,.26,k,.022,8)
    if i<3:
        for j in range(5): r=random.Random(i*9+j); b.ball((r.uniform(-.11,.11),r.uniform(-.11,.11),.30+r.uniform(-.03,.14)),r.uniform(.11,.17),g,2,jit=.09,seed=i*9+j)
    else: b.ball((0,0,.36),.2,g,2,(1,1,1.25),.10,i)
    return b.mesh(f'tree{i}')
def palm(i=0):
    b=B(); k=C('palmtrunk',142,112,78); g=C('palmleaf',92,138,52,var=.2); q=random.Random(i); lean=.10
    for j in range(8): b.cyl((lean*(j/7)**2,0,.05+j*.095),.026-.001*j,.10,k,n=8)
    top=Vector((lean,0,.80))
    for j in range(9):
        a=j*2*math.pi/9+q.random()*.3; d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-d.y,d.x,0)); P=[top+d*(u*.40)+Vector((0,0,.10*u*2-.42*u*u)) for u in (0,.33,.66,1)]; W=[.02,.055,.045,.004]
        for u in range(3): b.poly([P[u]-s*W[u],P[u+1]-s*W[u+1],P[u+1]+s*W[u+1],P[u]+s*W[u]],g)
    for j in range(3): b.ball(top+Vector((.05*math.cos(j*2.1),.05*math.sin(j*2.1),-.03)),.032,C('nut',150,120,50),1)
    return b.mesh(f'palm{i}')
def rubber():
    b=B(); k=C('rubbertrunk',176,160,140); g=C('rubberleaf',96,138,58,bump=.6,var=.15); b.cyl((0,0,.27),.030,.56,k,.022,10)
    for j in range(4): r=random.Random(j); b.ball((r.uniform(-.08,.08),r.uniform(-.08,.08),.62+r.uniform(-.03,.08)),.12,g,2,jit=.1,seed=j)
    b.cyl((.0,-.045,.2),.032,.05,C('cup',250,246,236,var=0),.038,12); b.box((0,-.030,.27),(.05,.012,.10),C('cut',214,150,92,var=0),ry=.5); return b.mesh('rubber')
def house(wall,roof,stilt=False,w=.5,d=.4,h=.26,door=(120,70,44)):
    b=B(); z=.14 if stilt else 0; W=C('w%d_%d_%d'%wall,*wall,var=.06); R=C('r%d_%d_%d'%roof,*roof,var=.08); wh=C('trim',250,244,228,var=0)
    if stilt:
        for x in (-1,0,1):
            for y in (-1,1): b.cyl((x*w*.42,y*d*.4,z/2),.018,z,C('stilt',110,80,56),n=8)
    b.box((0,0,z+h/2),(w,d,h),W,bev=.008); b.roof((0,0,z+h),w,d,.17,R,over=.055)
    b.box((-.10*w/.5,-d/2-.004,z+.085),(.085,.016,.17),C('d%d_%d_%d'%door,*door,var=0)); 
    for x in (.10,): b.box((x*w/.5,-d/2-.003,z+.145),(.13,.014,.11),wh); b.box((x*w/.5,-d/2-.007,z+.145),(.105,.014,.085),C('glass',60,86,104,rough=.15,var=0))
    b.box((w/2+.003,0,z+.145),(.014,.13,.11),wh); b.box((w/2+.007,0,z+.145),(.014,.105,.085),C('glass',60,86,104)); return b.mesh('house')
def boat(c1,c2,roof=None,motor=False):
    b=B(); a=C('b%d_%d_%d'%c1,*c1,var=.04); e=C('b%d_%d_%d'%c2,*c2,var=.04); n=14; P=[]
    for i in range(n+1):
        u=i/n; w=.115*(1-(2*u-1)**4)**.6*(1 if u<.6 else 1-(u-.6)*.6)+.004; z=.10+.13*max(0,u-.55)**1.5*2.4; P.append((-.42+.84*u,w,z))
    for i in range(n):
        (x0,w0,z0),(x1,w1,z1)=P[i],P[i+1]
        for s in (1,-1): b.poly([(x0,s*w0,z0),(x1,s*w1,z1),(x1,s*w1*.55,.0),(x0,s*w0*.55,.0)][::s],a,True); b.poly([(x0,s*w0,z0),(x1,s*w1,z1),(x1,s*w1*.78,z1),(x0,s*w0*.78,z0)][::-s],e); b.poly([(x0,s*w0*.78,z0),(x1,s*w1*.78,z1),(x1,0,.035),(x0,0,.035)][::-s],C('hullin',150,104,66,var=0))
    for x in (-.2,0,.18): b.box((x,0,.085),(.05,.17,.014),C('bench',196,150,96,var=0))
    if roof:
        R=C('b%d_%d_%d'%roof,*roof,var=.04)
        for x in (-.26,.14):
            for s in (-1,1): b.cyl((x,s*.085,.19),.007,.22,C('pole',240,236,224,var=0),n=6)
        b.box((-.06,0,.305),(.50,.25,.022),R,bev=.008)
    return b.mesh('boat')
def person(c,h=(40,30,28)):
    b=B(); b.cyl((0,0,.06),.030,.12,C('p%d_%d_%d'%c,*c,var=0),.020,10); b.ball((0,0,.145),.026,C('skin',206,150,110,var=0),2); b.ball((0,.004,.152),.027,C('h%d_%d_%d'%h,*h,var=0),2,(1.02,1,.95)); return b.mesh('person')
def choley(c1,c2):       # Kampung Wai's decorated carts
    b=B(); a=C('c%d_%d_%d'%c1,*c1,var=0); e=C('c%d_%d_%d'%c2,*c2,var=0); dk=C('tyre',36,34,36,var=0); wh=C('trim',250,244,228,var=0)
    b.box((-.05,0,.11),(.34,.22,.10),a,bev=.012); b.box((-.05,0,.17),(.30,.18,.02),e)
    for x in (-.20,.10):
        for s in (-1,1): b.cyl((x,s*.10,.27),.008,.24,wh,n=6)
    b.box((-.05,0,.40),(.42,.30,.03),e,bev=.012); b.roof((-.05,0,.41),.40,.28,.07,a)
    for j in range(9): b.ball((-.25+j*.05,-.15,.375),.019,wh if j%2 else a,1)
    for x in (-.17,.07):
        for s in (-1,1): b.cyl((x,s*.115,.055),.055,.03,dk,axis='Y',n=16)
    b.box((.20,0,.13),(.16,.05,.07),C('moto',200,40,44,var=0),bev=.012); b.cyl((.27,0,.055),.055,.025,dk,axis='Y',n=16); b.box((.24,0,.20),(.02,.13,.014),dk); return b.mesh('choley')
def bus():
    b=B(); red=C('busred',206,44,38,rough=.28,var=0); cr=C('buscream',250,238,212,rough=.3,var=0); gl=C('busglass',34,52,66,rough=.08,var=0); dk=C('tyre',36,34,36,var=0); ch=C('chrome',220,214,200,rough=.25,metal=.8,var=0); ye=C('busyellow',250,190,60,rough=.3,var=0)
    b.box((0,0,.155),(.98,.30,.17),red,bev=.035); b.box((0,0,.315),(.97,.295,.21),cr,bev=.045); b.box((0,0,.235),(.985,.306,.022),ye,bev=.006)
    b.box((0,0,.325),(.86,.302,.105),gl,bev=.012); b.box((.475,0,.315),(.03,.255,.135),gl,bev=.012); b.box((-.478,0,.33),(.02,.22,.09),gl,bev=.01)
    for x in (-.29,-.145,0,.145,.29): b.box((x,0,.325),(.016,.306,.108),cr)
    b.box((0,0,.425),(.80,.24,.012),ch)
    for x,y,d,c in ((-.24,.02,(.16,.11,.07),(150,92,50)),(-.05,-.03,(.13,.15,.085),(60,110,120)),(.11,.03,(.12,.10,.06),(214,150,60)),(.25,-.02,(.13,.13,.075),(178,70,60))): b.box((x,y,.431+d[2]/2),d,C('bag%d'%c[0],*c,var=0),bev=.012); b.box((x,y,.431+d[2]/2),(.018,d[1]+.006,d[2]+.006),C('strap',70,46,30,var=0))
    for x in (-.29,.30):
        for s in (-1,1): b.cyl((x,s*.138,.075),.075,.045,dk,axis='Y',n=24); b.cyl((x,s*.159,.075),.040,.010,ch,axis='Y',n=16)
    for s in (-1,1): b.ball((.492,s*.095,.145),.030,C('lamp',255,240,190,emit=2.5,var=0),2,(.5,1,1)); b.box((-.492,s*.11,.15),(.012,.04,.05),C('tail',230,30,24,emit=1,var=0)); b.box((.44,s*.175,.33),(.02,.03,.06),dk,bev=.006)
    b.box((.492,0,.115),(.02,.20,.03),ch,bev=.006); return b.mesh('bus')
