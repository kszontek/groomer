# Rzezbi psa i sieje siersc: blender -b --factory-startup -P pies.py -- <id> [podglad]
import bpy,bmesh,math,json,sys,numpy as np,openvdb
from mathutils import Vector
import os; KAT=os.path.dirname(os.path.abspath(__file__)).replace(chr(92),'/')
from mathutils.kdtree import KDTree
from mathutils.bvhtree import BVHTree
A=sys.argv[sys.argv.index('--')+1:]; ID=A[0]; OUT=os.path.normpath(KAT+'/../dane/zwierz').replace(chr(92),'/')+'/'; sys.path.insert(0,KAT)
from rasy import RASY,WZORY
D=RASY[ID]; rng=np.random.default_rng(11); a3=lambda *p:np.array(p,float)
def gl(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
G_=D.get('glowa',{}); FO=G_.get('fafle_opad',.024); FA=G_.get('fafle',0); PO=G_.get('poduszki',0); MU=G_.get('pysk',1.); PW=G_.get('pysk_szer',1.); PH=G_.get('pysk_wys',1.); US,UL=G_.get('ucho_szer',1.),G_.get('ucho_dl',1.); EB=G_.get('uszy','wiszace'); OC=G_.get('oko',(.2405,.0365,.8065,.0140,.42)); NS=G_.get('nos',1.); DYSZ=D.get('dysz',1); POZA=D.get('poza','stoi'); KX=G_.get('skala',1.); SZP,SZX=G_.get('szp',.036),G_.get('szx',.208); KU=.84 if G_.get('pysk_szer',1.)>1.2 and 'szp' not in G_ else 1.; UX,UG,UB_=G_.get('ucho_x',0.),G_.get('ucho_g',0.),G_.get('ucho_b',1.)
CZ=G_.get('czaszka',(.086,.073,.068)); C0=a3(.150,0,.755); mx=lambda x:.225+(x-.225)*MU; NZ=G_.get('nos_z',.7785); NX=mx(.342)+G_.get('nos_x',0)
if POZA=='siedzi': H0=a3(*D.get('H0',tuple(C0)))
else:
    hw,bl,cw,cd=[D[k] for k in('hw','bl','cw','cd')]; nl,na=D.get('szyja',.2),D.get('szyja_kat',.9); lr=D.get('noga',1.)*cw*.30; zt=hw-cd*D.get('zad_wys',.95); S0=a3(bl*.42,0,hw-cd*.55); H0=S0+nl*a3(math.cos(na),0,math.sin(na))
gh=lambda p:H0+(np.array(p,float)-C0)*KX                # punkt glowy (uklad wzorca) -> swiat
# ---- kosci
if POZA=='siedzi':
    TA=[(-.33,0,.12),(-.41,.015,.105),(-.49,.03,.125),(-.56,.04,.165)]
    KO=[('root',None,(0,0,0)),('miednica','root',(-.25,0,.18)),('kregoslup','miednica',(-.12,0,.34)),('klatka','kregoslup',(.0,0,.47)),('szyja','klatka',(.07,0,.60))]; NG={}
    for s,q in((1,'l'),(-1,'p')): NG[q]=dict(r=(.07,.085*s,.47),p=(.06,.10*s,.32),l=(.10,.097*s,.085),u=(-.24,.09*s,.19),g=(-.105,.135*s,.20),s=(-.27,.145*s,.065),lp=(.112,.097*s),sp=(-.135,.155*s))
else:
    ze=hw-2*cd+.018*hw/.3; TT=D.get('ogon','dlugi'); tb=a3(-bl*.62-cw*.25,0,hw-cd*.55); ol=D.get('ogon_dl',.3)
    if TT=='dlugi': TA=[tb,tb+a3(-.42,0,-.18)*ol,tb+a3(-.76,0,-.24)*ol,tb+a3(-1.0,0,-.08)*ol]
    elif TT=='gora': TA=[tb,tb+a3(-.22,0,.30)*ol,tb+a3(-.30,0,.66)*ol,tb+a3(-.24,0,1.)*ol]
    elif TT=='zawiniety': 
        f_=np.linspace(-.35,2.35*math.pi,19); R_=ol*.46*(1-.42*np.clip(f_/7.4,0,1)); OGP=tb+np.stack([-R_*np.sin(f_)-ol*.02,ol*.05+ol*.42*f_/6.28,ol*.40-R_*np.cos(f_)],1); OGP[0]=tb; TA=[OGP[0],OGP[6],OGP[12],OGP[18]]
    elif TT=='sierp':
        f_=np.linspace(0,4.0,19); R_=ol*.27; OGP=tb+np.stack([-R_*np.sin(f_)-.02*ol,ol*.05*f_,R_*1.05*(1-np.cos(f_))+R_*.25*np.sin(np.clip(f_,0,1.57))],1); OGP[0]=tb; TA=[OGP[0],OGP[5],OGP[10],OGP[18]]
    elif TT=='pompon': TA=[tb,tb+a3(-.16,0,.40)*ol,tb+a3(-.22,0,.80)*ol,tb+a3(-.24,0,1.)*ol]
    else: TA=[tb,tb+a3(-.4,0,-.1)*ol,tb+a3(-.7,0,-.25)*ol,tb+a3(-1,0,-.4)*ol]
    KO=[('root',None,(0,0,0)),('miednica','root',(-bl*.42,0,zt)),('kregoslup','miednica',(-bl*.12,0,hw-cd)),('klatka','kregoslup',(bl*.18,0,hw-cd)),('szyja','klatka',tuple(S0))]; NG={}
    for s,q in((1,'l'),(-1,'p')): sy=cw*D.get('rozstaw',.62); NG[q]=dict(r=(bl*.44,sy*s,hw-cd*.95),p=(bl*.35,sy*1.06*s,max(ze,hw*.45)),l=(bl*.415,sy*1.04*s,hw*.15),u=(-bl*.46,sy*.95*s,hw-cd*.95),g=(-bl*.33,sy*1.15*s,hw*.46),s=(-bl*.61,sy*1.05*s,hw*.235),lp=(bl*.42,sy*1.04*s),sp=(-bl*.585,sy*1.08*s))
t_=lambda v:tuple(float(x) for x in v)
KO+=[('glowa','szyja',t_(gh(C0))),('zuchwa','glowa',t_(gh((.195,0,.752)))),('jezyk','zuchwa',t_(gh((.24,0,.748)))),('jezyk2','jezyk',t_(gh((mx(.300)+.017,0,.7345))))]
UB=dict(wiszace=((.150,.070,.838),(.158,.112,.775)),klapy=((.128,.052,.838),(.134,.080,.785)))
ub=UB.get(EB,((.140,G_.get('ucho_y',.045),.850),(.140,G_.get('ucho_y',.045)*1.25,.89)))
for s,q in((1,'l'),(-1,'p')): KO.append(('ucho_'+q,'glowa',t_(gh((ub[0][0],ub[0][1]*s,ub[0][2])))))
for s,q in((1,'l'),(-1,'p')): KO.append(('ucho2_'+q,'ucho_'+q,t_(gh((ub[1][0],ub[1][1]*s,ub[1][2])))))
KO+=[('ogon1','miednica',t_(TA[0])),('ogon2','ogon1',t_(TA[1])),('ogon3','ogon2',t_(TA[2]))]
for q in 'lp': n_=NG[q]; KO+=[('ramie_'+q,'klatka',t_(n_['r'])),('przed_'+q,'ramie_'+q,t_(n_['p'])),('lapa_'+q,'przed_'+q,t_(n_['l'])),('udo_'+q,'miednica',t_(n_['u'])),('golen_'+q,'udo_'+q,t_(n_['g'])),('stopa_'+q,'golen_'+q,t_(n_['s']))]
if POZA!='siedzi':
    FS=D.get('lapa',1.)*lr/.030
    for q in 'lp': n_=NG[q]; KO+=[('palp_'+q,'lapa_'+q,(n_['lp'][0]+.002*FS,n_['lp'][1],.030*FS)),('palt_'+q,'stopa_'+q,(n_['sp'][0]+.000*FS,n_['sp'][1],.030*FS))]
KI={k[0]:i for i,k in enumerate(KO)}
# ---- bryly
def stozek(P,a,b,ra,rb):
    a,b=np.array(a),np.array(b); ba=b-a; t=np.clip((P-a)@ba/(ba@ba),0,1); return np.linalg.norm(P-(a+t[:,None]*ba),axis=1)-(ra+(rb-ra)*t)
def klapa(P,b,l,n_,h_,w_,gr_,okr,zw=0.,od=-1.,do=2.):                # plaska klapa ucha: b nasada, l kierunek dlugosci, n_ normalna, zw = wywiniecie konca
    l=np.array(l,float); l/=np.linalg.norm(l); n_=np.array(n_,float); n_-=l*(l@n_); n_/=np.linalg.norm(n_); q=P-np.array(b); z=q@l; y=q@np.cross(l,n_); x=q@n_; t=np.clip(z/h_,0,1); x=x-zw*h_*t*t+.22*w_*(np.abs(y)/w_)**2; ww=w_*np.maximum(.001,1-t**okr)*(.86+.30*np.sin(np.clip(t*1.25,0,1)*3.14)); d2=np.hypot(np.maximum(np.abs(y)-ww,0),np.maximum(np.maximum(z-h_,-z),0)); d=np.sqrt(d2**2+x**2)-gr_*(1-.45*t); return np.maximum(d,np.maximum(od*h_-z,z-do*h_)) if od>-1 or do<2 else d
def elip(P,c,r,R=None):
    q=P-np.array(c); q=q@R if R is not None else q; r=np.array(r); k0=np.linalg.norm(q/r,axis=1); k1=np.linalg.norm(q/r**2,axis=1); return np.where(k0<1e-6,-r.min(),k0*(k0-1)/np.maximum(k1,1e-9))
def trojkat(P,b,h_,w_,gr_,pochyl,s,okr):               # stojace ucho: splaszczony stozek z wglebieniem
    q=P-np.array(b); c,sn=math.cos(pochyl*s),math.sin(pochyl*s); y=q[:,1]*c-q[:,2]*sn; z=q[:,1]*sn+q[:,2]*c; x=q[:,0]+z*.10; t=np.clip(z/h_,-.15,1); ww=w_*(1-np.clip(t,0,1)**okr)*(1+.12*np.sin(np.clip(t,0,1)*3.1)); d2=np.hypot(np.maximum(np.abs(y)-ww,0),np.maximum(np.maximum(z-h_,-.12*h_-z),0)); xc=(np.clip(np.abs(y)/np.maximum(ww,w_*.25),0,1.2)**2)*np.maximum(ww,w_*.25)*MUSZLA; return np.maximum(np.sqrt(d2**2+(x-xc)**2)-gr_*(1-.42*np.clip(t,0,1)),-1)
MUSZLA=G_.get('muszla',.62)
def srodek_ucha(Q):       # 1 w srodku malzowiny, 0 na brzegu
    o=np.zeros(len(Q))
    if EB not in('stojace','okragle'): return o
    h_,w_,po,ok_=.105*UL,.040*US,G_.get('ucho_kat',.22),G_.get('ucho_okr',1.25)
    for s in(1,-1): q=Q-a3(.140,G_.get('ucho_y',.045)*s,.842); c,sn=math.cos(po*s),math.sin(po*s); y=q[:,1]*c-q[:,2]*sn; z=q[:,1]*sn+q[:,2]*c; t=np.clip(z/h_,0,1); ww=w_*(1-t**ok_)*(1+.12*np.sin(t*3.1)); o=np.maximum(o,gl(.86,.50,np.abs(y)/np.maximum(ww,1e-4))*gl(1.0,.82,t)*(z>-.01))
    return o
def ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
BR=[]; HL=False
def S(b,a,c,ra,rb,k=.03): BR.append((b,'s',(a,c,ra,rb),k,HL))
def E(b,c,r,k=.03,R=None): BR.append((b,'e',(c,r,R),k,HL))
G=D.get('grubosc',1.)
if POZA=='siedzi':
    S('miednica',(-.25,0,.18),(-.14,0,.31),.112*G,.112*G,.05); S('kregoslup',(-.14,0,.31),(.0,0,.47),.110*G,.112*G,.06); E('klatka',(.030,0,.425),(.120*G,.122*G,.150),.06,ry(-.22)); S('klatka',(.0,0,.49),(.050,0,.555),.112,.100,.06); S('szyja',(.045,0,.55),tuple(H0+a3(.0,0,.0)),.100,.082,.06); FS=1.12; ry_=.099; rs_=.156
    for s,q in((1,'l'),(-1,'p')):
        S('ramie_'+q,(.06,.082*s,.49),(.055,.100*s,.33),.068,.050,.05); S('przed_'+q,(.055,.100*s,.33),(.095,.098*s,.09),.048,.037,.03); S('lapa_'+q,(.095,.098*s,.09),(.112,.097*s,.045),.037,.037,.02)
        S('udo_'+q,(-.235,.085*s,.19),(-.105,.132*s,.205),.088,.062,.05); S('golen_'+q,(-.105,.135*s,.20),(-.265,.147*s,.07),.055,.028,.035); S('stopa_'+q,(-.268,.147*s,.055),(-.135,.155*s,.030),.027,.028,.02)
    LX,SX=.130,-.115
else:
    kk=min(.06,cw*.55); br=D.get('brzuch',.86); FS=D.get('lapa',1.)*lr/.030; LX,SX=NG['l']['lp'][0]+.022*FS,NG['l']['sp'][0]+.022*FS; ry_=NG['l']['lp'][1]; rs_=NG['l']['sp'][1]
    E('klatka',(bl*.27,0,hw-cd),(bl*.36,cw,cd),kk); E('kregoslup',(-bl*.08,0,hw-cd*br),(bl*.42,cw*.94*G,cd*br),kk); E('miednica',(-bl*.40,0,hw-cd*D.get('zad_wys',.95)),(bl*.28,cw*.95*D.get('zad',1.),cd*.92*D.get('zad',1.)),kk); S('klatka',(bl*.30,0,hw-cd*.75),S0,cw*.86,cw*.74,kk); nr=D.get('szyja_gr',.72)
    S('szyja',S0,tuple(gh(C0)-a3(.0,0,.0)),cw*nr,CZ[1]*KX*.80,kk)
    MI=D.get('miesnie',.6); dn=lambda w,v:tuple(np.array(w)+np.array(v))
    for s,q in((1,'l'),(-1,'p')):
        n=NG[q]; r_,p_,l_,u_n,g_n,s_n=[np.array(n[k]) for k in('r','p','l','u','g','s')]; Y=lambda v:np.array([0,v*s,0])
        S('ramie_'+q,n['r'],n['p'],lr*1.75,lr*1.22,kk*.8); S('przed_'+q,n['p'],n['l'],lr*1.22,lr*.80,kk*.4)
        E('przed_'+q,p_*.80+l_*.20+a3(-.10*lr,.10*lr*s,0),(lr*1.12,lr*1.02,(p_-l_)[2]*.34),kk*.35)                   # brzusiec przedramienia
        E('przed_'+q,p_+a3(-lr*.95,lr*.10*s,lr*.30),(lr*.55,lr*.50,lr*.75),kk*.30)                                     # lokiec
        E('lapa_'+q,l_+a3(0,0,0),(lr*.92,lr*.95,lr*1.0),kk*.25); S('lapa_'+q,n['l'],(n['lp'][0]-.004*FS,n['lp'][1],.040*FS),lr*.80,lr*.92,kk*.3); E('lapa_'+q,l_+a3(-lr*.85,0,-lr*.35),(lr*.34,lr*.36,lr*.42),kk*.10)   # nadgarstek, srodrecze, poduszka
        E('klatka',r_+a3(-bl*.10,-cw*.06*s,cd*.34),(cd*.36,cw*.40,cd*.62),kk*.45,ry(.35)); S('ramie_'+q,r_+a3(-bl*.09,.10*cw*s,cd*.10),p_+a3(-lr*.6,lr*.15*s,lr*.6),lr*1.55,lr*.85,kk*.45)   # lopatka, triceps
        E('klatka',(bl*.50,cw*.40*s,hw-cd*1.02),(cd*.40,cw*.42,cd*.50),kk*.6)                                           # piers
        ud=D.get('udo',1.); S('udo_'+q,n['u'],n['g'],lr*2.5*ud,lr*1.65*ud,kk*.8); E('udo_'+q,u_n*.55+g_n*.45+a3(-lr*1.15,lr*.20*s,-lr*.3),(lr*1.75,lr*1.25,lr*2.6),kk*.5,ry(-.30))
        S('golen_'+q,n['g'],n['s'],lr*1.50,lr*.72,kk*.5); E('golen_'+q,g_n*.72+s_n*.28+a3(-lr*.42,lr*.05*s,0),(lr*1.05,lr*.95,lr*1.9),kk*.35,ry(.65)); S('golen_'+q,g_n*.45+s_n*.55+a3(-lr*.85,0,lr*.1),s_n+a3(-lr*.62,0,lr*.45),lr*.42,lr*.36,kk*.12)   # lydka, sciegno
        E('stopa_'+q,s_n+a3(-lr*.62,0,lr*.42),(lr*.46,lr*.52,lr*.62),kk*.18); S('stopa_'+q,n['s'],(n['sp'][0]-.004*FS,n['sp'][1],.040*FS),lr*.78,lr*.88,kk*.3)                         # pieta
PZ=[]; PAL=G_.get('palce',1.)
for s,q in((1,'l'),(-1,'p')):
    for b_,x_,y_ in(('palp_'+q,LX,ry_*s),('palt_'+q,SX,rs_*s)):
        E(b_,(x_-.010*FS,y_,.030*FS),(.030*FS,.0315*FS,.0265*FS),.014*FS); E(b_,(x_+.004*FS,y_,.010*FS),(.018*FS,.021*FS,.010*FS),.006*FS)      # srodstopie i duza poduszka
        for dy in(-.0245,-.0085,.0085,.0245):
            f=.0090 if abs(dy)<.01 else -.0030; w=.0118 if abs(dy)<.01 else .0110
            S(b_,(x_+(.006 if abs(dy)<.01 else .001)*FS,y_+dy*.84*FS,.0350*FS),(x_+(.021+f)*FS,y_+dy*1.0*FS,.0245*FS),.0115*FS,w*1.04*FS,.0045*FS); E(b_,(x_+(.029+f)*FS,y_+dy*1.05*FS,.0145*FS),(.0135*FS,w*FS,.0138*FS),.0040*FS); PZ.append((b_,x_+(.036+f)*FS,y_+dy*1.05*FS))
tr=D.get('ogon_gr',1.)*(.024 if POZA=='siedzi' else cw*.22)
if D.get('ogon')!='brak':
    if D.get('ogon') in('zawiniety','sierp'):
        for i in range(len(OGP)-1): t=i/(len(OGP)-1); S('ogon%d'%(1+min(2,int(t*3))),OGP[i],OGP[i+1],tr*(1-.45*t),tr*(1-.45*(t+1/len(OGP))),tr*.35)
    else: [S('ogon%d'%(i+1),TA[i],TA[i+1],tr*(1-.2*i),tr*(.8-.2*i),tr if i==0 else tr*.22) for i in range(3)]
if D.get('ogon')=='pompon': E('ogon3',TA[3],(cw*.42,)*3,.02)
HL=True
E('glowa',(.172,0,.803),CZ,.035); E('glowa',(.222,0,.818),(.034,CZ[1]*.71,.030),.03)
for s in(1,-1): S('glowa',(.228,.015*s*PW,.775),(mx(.318),.013*s*PW,.761),.037*PW*.5+.0185,.027*PW,.022); E('glowa',(.200,.043*s*G_.get('policzki',1.),.772),(.040,.032*G_.get('policzki',1.),.034),.03)
S('glowa',(.225,0,.792),(mx(.335),0,.778+(PH-1)*.02-G_.get('kufa_op',0.)),.032*PH,.021*PH,.02)
for s in(1,-1):                                         # walki brwiowe: stop i oko osadzone glebiej
    if G_.get('brwi',0): E('glowa',(.226,.024*s,OC[2]+.030),(.021*G_['brwi'],.024,.0145),.014)
S('zuchwa',(.195,0,.742),(mx(.300),0,(.722 if DYSZ or FA else .7385)+(0 if PO else G_.get('broda',0))),.031*PW**.5*G_.get('zuchwa_gr',1.),.019*PW*G_.get('zuchwa_gr',1.),.012)

if FA:                                                  # krotka kufa: szeroka zuchwa, obwisle fafle, policzki, walek nad nosem
    fx=mx(.318)+.010; E('zuchwa',(fx-.004,0,.7235),(.024,.024*FA,.0135),.010); E('zuchwa',(fx-.022,0,.728),(.030,.036*FA,.018),.014)
    for s in(1,-1):
        E('glowa',(fx+.003,.0205*s*FA,.7565),(.0245,.0235*FA,.0245),.008); E('glowa',(fx-.010,.0385*s*FA,.7440),(.0220,.0165*FA,.0270),.012); E('glowa',(.196,.056*s*FA,.768),(.036,.024*FA,.034),.022); E('glowa',(.222,.036*s,.836),(.022,.024,.014),.016)
    S('glowa',(fx+.010,-.016*FA,.8035),(fx+.010,.016*FA,.8035),.0095,.0095,.006)
if PO:                                                  # koty i gryzonie: poduszki wasow i mala broda
    fx=mx(.318)+.010
    for s in(1,-1): E('glowa',(fx+.004,.0105*s*PO,.7665),(.018,.0135*PO,.0125),.010)
    E('zuchwa',(fx-.004,0,.7500),(.016,.0125*PO,.0085),.010)
for s,q in((1,'l'),(-1,'p')):
    if EB=='wiszace': S('ucho_'+q,(.150+UX,.062*s,.838+UG),(.157+UX,.104*UB_*s,.805+UG),.020,.016,.02); E('ucho_'+q,(.158+UX,.112*UB_*s,.80+UG-.030*UL),(.040*US,.0105,.052*UL),.018,rx(-.10*s)); E('ucho2_'+q,(.163+UX,.118*UB_*s,.80+UG-.095*UL),(.037*US,.0095,.050*UL),.02,rx(.03*s))
    elif EB=='klapy':
        S('ucho_'+q,(.124,.030*s,.842),(.121,.074*s,.843),.020,.013,.014); K_=((.120,.070*s,.846),(.14,G_.get('ucho_od',.60)*s,-1.),(.25,1.*s,.55),.150*UL,.036*US,.0070,2.6,-.16); BR.append(('ucho_'+q,'k',K_+(-.9,.5),.010,True)); BR.append(('ucho2_'+q,'k',K_+(.42,1.9),.006,True))
    elif EB=='zagiete': uy=G_.get('ucho_y',.056); S('ucho_'+q,(.146,(uy-.008)*s,.852),(.156,(uy+.006)*s,.861),.014,.011,.014); BR.append(('ucho2_'+q,'k',((.156,(uy+.004)*s,.864),G_.get('ucho_l',(.62,.50,-.62))*np.array((1,s,1)),(.55,.45*s,.70),.056*UL,.030*US,.0052,G_.get('ucho_okr',1.7),.10),.008,True))
    else:
        yb=G_.get('ucho_y',.045); BR.append(('ucho_'+q,'t',((.140,yb*s,.842),.105*UL,.040*US,.0098,G_.get('ucho_kat',.22),s,G_.get('ucho_okr',1.25)),.024,True)); BR.append(('ucho2_'+q,'t',((.140,yb*s,.842),.105*UL,.040*US,.0098,G_.get('ucho_kat',.22),s,G_.get('ucho_okr',1.25)),.004,True))
HL=False
def bryla(b,P):
    t,p=b[1],b[2]; Q=(P-H0)/KX+C0 if b[4] else P; d=stozek(Q,*p) if t=='s' else elip(Q,*p) if t=='e' else klapa(Q,*p) if t=='k' else trojkat(Q,*p)
    if t=='t': z=Q[:,2]-p[0][2]; d=np.where(b[0].startswith('ucho2'),np.maximum(d,.45*p[1]-z),np.maximum(d,z-.55*p[1]))
    return d*KX if b[4] else d
GOT=False; LB=G_.get('powieka',1.13); OT=G_.get('otwor',(.84,.66,.56)); SK=G_.get('skos',.10)
def migdal(Q,s):                                       # (w glab oka, odleglosc od brzegu szpary powiek)
    ca,sa=math.cos(OC[4]),math.sin(OC[4]); q=Q-a3(OC[0],OC[1]*s,OC[2]); x=q[:,0]*ca+q[:,1]*s*sa; y=-q[:,0]*sa+q[:,1]*s*ca; z=q[:,2]-y*SK; w=OC[3]*OT[0]; t=np.clip(np.abs(y)/w,0,1); k=(1-t*t)**.75; return x,np.where(np.abs(y)>w,np.hypot(np.abs(y)-w,z),np.maximum(z-k*OC[3]*OT[1],-k*OC[3]*OT[2]-z))
def usta(Q):                                            # linia zamknietego pyska: 1 na linii
    ay=np.abs(Q[:,1]); u=G_.get('usta',(.026,.030,.010)); z0=NZ-u[0]*(NS**.5)*PH; W=u[1]*PW; t=np.clip(ay/W,0,1.4); zc=z0-u[2]*np.sin(np.minimum(t,1)*math.pi*.62)+.010*np.maximum(t-.85,0)**2*4 if not FA else z0-FO*np.minimum(t,1.05)**1.5; m=np.exp(-((Q[:,2]-zc)/.0024)**2)*gl(1.35,1.0,ay/W); f=np.exp(-(ay/.0016)**2)*gl(z0-.002,z0+.001,Q[:,2])*gl(NZ-.004*NS,NZ-.012*NS,Q[:,2]); return np.maximum(m,f*.8)*gl(NX-.075,NX-.050,Q[:,0])
def bruzda(u,wd,am): return am*(np.exp(-(u/wd)**2)-.50*np.exp(-((np.abs(u)-2.1*wd)/(1.35*wd))**2))
def palce(P):                                          # przerwy miedzy palcami 0..1
    m=np.zeros(len(P))
    for s in(1,-1):
        for x_,y_ in((LX,ry_*s),(SX,rs_*s)): y=np.abs(P[:,1]-y_); g_=np.minimum(y,np.abs(y-.0170*FS)); m=np.maximum(m,np.exp(-(g_/(.0022*FS))**2)*gl(x_+.013*FS,x_+.028*FS,P[:,0])*gl(x_+.09*FS,x_+.07*FS,P[:,0])*gl(.052*FS,.036*FS,P[:,2])*(y<.05*FS))
    return m
def sdf(P):
    d=np.full(len(P),1e3)
    for b in BR:
        q=bryla(b,P); k=b[3]*(KX if b[4] else 1); h=np.maximum(k-np.abs(d-q),0)/k; d=np.minimum(d,q)-h*h*k*.25
    return dodatki(P,d) if GOT else d
def zasieg(b):                                          # pudelko bryly w swiecie (z zapasem) - liczymy tylko obok niej
    p=b[2]; t=b[1]; q=np.array([p[0],p[1]]) if t=='s' else np.array([p[0]]); r=max(p[2],p[3]) if t=='s' else max(p[1]) if t=='e' else p[3]+p[4] if t=='k' else p[1]+p[2]; q=gh(q) if b[4] else q; e=KX if b[4] else 1; r=r*e+.030+b[3]*e; return q.min(0)-r,q.max(0)+r
def plaster(i):                                         # jeden przekroj x siatki
    x=ax[0][i]; d=np.full((n[1],n[2]),1e3)
    for b,(a_,b_) in zip(BR,ZAS):
        if x<a_[0] or x>b_[0]: continue
        j0,k0=[max(0,int((a_[c]-lo[c])/h)) for c in(1,2)]; j1,k1=[min(n[c],int((b_[c]-lo[c])/h)+2) for c in(1,2)]
        if j1<=j0 or k1<=k0: continue
        Y,Z=XX[j0:j1,k0:k1],YY[j0:j1,k0:k1]; q=bryla(b,np.stack([np.full(Y.size,x),Y.ravel(),Z.ravel()],1)).reshape(Y.shape); k=b[3]*(KX if b[4] else 1); e=d[j0:j1,k0:k1]; hh_=np.maximum(k-np.abs(e-q),0)/k; d[j0:j1,k0:k1]=np.minimum(e,q)-hh_*hh_*k*.25
    m=np.abs(d)<.04; P=np.stack([np.full(m.sum(),x),XX[m],YY[m]],1)
    if len(P): d[m]=dodatki(P,d[m])
    m=YY<.012; d[m]=np.maximum(d[m],-YY[m]+.001); return d
def dodatki(P,d):
    Q=(P-H0)/KX+C0
    for s in(1,-1):                                     # powieki: pelna kula wtopiona w glowe, z wycieciem w ksztalcie migdala
        q=(np.linalg.norm(Q-a3(OC[0],OC[1]*s,OC[2]),axis=1)-OC[3]*LB)*KX; k=.012*KX; h=np.maximum(k-np.abs(d-q),0)/k; d=np.minimum(d,q)-h*h*k*.25; x_,f_=migdal(Q,s); d=np.maximum(d,-np.maximum(f_,OC[3]*.05-x_)*KX)
    d=np.maximum(d,-elip(Q,(NX-.002*NS,0,NZ-.001*NS),(.0230*NS,.0192*NS,.0135*NS))*KX)
    if not DYSZ: d=d+.0035*KX*usta(Q)*min(1,NS*1.6)
    if FA:
        ay=np.abs(Q[:,1]); fr=gl(.180,.205,Q[:,0]); zm=G_.get('zmarszczki',1.)
        for z0,kz,am,wd in((.8235,1.15,.0040,.0026),(.836,.85,.0038,.0028),(.849,.55,.0030,.0030),(.861,.30,.0018,.0030)): d=d+zm*KX*bruzda(Q[:,2]-z0-kz*ay*.40+ay*ay*4.5,wd,am)*fr*gl(.050,.030,ay)
        d=d+KX*bruzda(ay-.0045,.0018,.0022)*fr*gl(.806,.815,Q[:,2])*gl(.850,.835,Q[:,2])*zm
        rr=np.hypot(ay*.90,(Q[:,2]-.762)*(1+.25*(Q[:,2]>.762))); d=d+KX*bruzda(rr-.0475*FA,.0028,.0046)*fr*gl(.838,.818,Q[:,2])*gl(.715,.735,Q[:,2]); d=d+KX*bruzda(rr-.066*FA,.0032,.0030*zm)*gl(.165,.185,Q[:,0])*gl(.83,.80,Q[:,2])
    if POZA!='siedzi':
        aS=H0-S0; lS=np.linalg.norm(aS); ts=(P-S0)@(aS/lS); rd=np.linalg.norm(P-S0-ts[:,None]*(aS/lS),axis=1); nS=gl(cw*1.9,cw*1.3,rd)*(Q[:,0]<.15)
        for t_f,am in D.get('faldy',()): d=d+bruzda(ts-t_f*lS+.10*cw*np.sin(P[:,1]*2.2/cw+1.3),.055*cw,am)*nS
        if MI>.7: zr=(P[:,2]-hw+cd)/cd; d=d+.0055*cw*MI*np.sin((P[:,0]+.35*P[:,2])*34/cw*.24)*gl(-.30*bl,-.12*bl,P[:,0])*gl(.34*bl,.20*bl,P[:,0])*gl(-.75,-.35,zr)*gl(.55,.1,zr)*gl(.55*cw,.8*cw,np.abs(P[:,1]))
    if DYSZ: q=np.maximum(np.maximum(np.abs(Q[:,2]-(.742-(Q[:,0]-.2)*.10))-(.0025+.0075*gl(.21,.29,Q[:,0])),np.abs(Q[:,1])-SZP),SZX-Q[:,0])*KX; d=np.maximum(d,-q)
    d=d+.0045*FS*palce(P)
    return np.maximum(d,-P[:,2]+.001)
def promien(o,u,t): v=sdf(gh(a3(*o)+a3(*u)*t[:,None])); i=np.nonzero(v<0)[0]; return t[i[-1]] if len(i) else t[0]
NX=promien((0,0,NZ),(1,0,0),np.linspace(.15,.45,1500))-.0045*NS-G_.get('nos_w',0.)
u_=(math.cos(OC[4]),math.sin(OC[4]),0); t0_=promien(OC[:3],u_,np.linspace(-.05,.05,1500)); e_o=t0_+OC[3]*(G_.get('wyp',.02)-1); OC=(OC[0]+u_[0]*e_o,OC[1]+u_[1]*e_o,*OC[2:]); GOT=True; [KO.append((n_+q,'glowa',tuple(float(v) for v in gh((OC[0],OC[1]*s,OC[2]))))) for n_ in('oko_','pow_') for s,q in((1,'l'),(-1,'p'))]; KI={k[0]:i for i,k in enumerate(KO)}; print('NOS',round(NX,4),'OKO',[round(float(v),4) for v in OC])
PT=np.array([p for b in BR for p in((H0+(np.array(b[2][0])-C0)*KX,) if b[4] else (np.array(b[2][0]),)+((np.array(b[2][1]),) if b[1]=='s' else ()))]); mar=.10 if POZA=='siedzi' else max(cw,cd)*1.15+.02+ (KX*.09); PT=np.vstack([PT,gh(a3(NX+.02,0,NZ))]); lo,hi=PT.min(0)-mar,PT.max(0)+mar; lo[2]=-.02; h=float(np.clip((np.prod(hi-lo)/9.5e6)**(1/3),.0009,.0034)); n=np.ceil((hi-lo)/h).astype(int); ax=[lo[i]+h*np.arange(n[i]) for i in range(3)]
gr=np.empty(n,np.float32); XX,YY=np.meshgrid(ax[1],ax[2],indexing='ij')
ZAS=[zasieg(b) for b in BR]
for i in range(n[0]): gr[i]=plaster(i)
def siatka(iso):
    g=openvdb.FloatGrid(1.0); g.copyFromArray(np.clip(gr,-.08,.08)); g.background=.08; pts,quads=g.convertToQuads(iso); return pts*h+lo,quads
def odch(P,e=min(.002,h)):
    N=np.stack([sdf(P+np.eye(3)[i]*e)-sdf(P-np.eye(3)[i]*e) for i in range(3)],1); return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def zmniejsz(P,Q,ile,g=0):
    me=bpy.data.meshes.new('x'); me.from_pydata(P.tolist(),[],Q.tolist()); o=bpy.data.objects.new('x',me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True)
    if g: m=o.modifiers.new('g','SMOOTH'); m.iterations=g; m.factor=.5; bpy.ops.object.modifier_apply(modifier='g')
    m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,ile/(2*len(Q))); m.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d'); me=o.data
    p=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',p); f=np.empty(len(me.polygons)*3,int); me.loops.foreach_get('vertex_index',f); bpy.data.objects.remove(o); return p.reshape(-1,3),f.reshape(-1,3)
def wagi(P,ostro=None):
    ostro=ostro or min(.020,h*7)
    d=np.full((len(P),len(KO)),9.)
    for b in BR: i=KI[b[0]]; d[:,i]=np.minimum(d[:,i],bryla(b,P))
    w=np.exp(-(d-d.min(1,keepdims=True))/ostro)
    gE=[KI[k] for k in KI if k.startswith('ucho')]; w[:,gE]=np.where(w[:,gE]<.25,0,w[:,gE]); gO=[KI[k] for k in KI if k.startswith('ogon')]; w[:,gO]=np.where(w[:,gO]<.15,0,w[:,gO])        # uszy nie ciagna szyi
    if DYSZ:
        Q=(P-H0)/KX+C0; zl=.742-(Q[:,0]-.2)*.10; mk=gl(.212,.238,Q[:,0])*(Q[:,2]>.66)*(Q[:,2]<.80); a_,b_=KI['glowa'],KI['zuchwa']; su=w[:,a_]+w[:,b_]; ud=(Q[:,2]<zl).astype(float); w[:,b_]=w[:,b_]*(1-mk)+su*ud*mk; w[:,a_]=w[:,a_]*(1-mk)+su*(1-ud)*mk
    i4=np.argsort(-w,1)[:,:4]; v=np.take_along_axis(w,i4,1); v[v<.03]=0; return i4.astype(np.uint8),(v/v.sum(1,keepdims=True)).astype(np.float32)
def probka(P):                                          # trojliniowy odczyt siatki odleglosci
    q=np.clip((P-lo)/h,0,np.array(gr.shape)-1.001); i=q.astype(int); f=q-i; o=0
    for a_ in(0,1):
        for b_ in(0,1):
            for c_ in(0,1): o=o+gr[i[:,0]+a_,i[:,1]+b_,i[:,2]+c_]*np.abs(1-a_-f[:,0])*np.abs(1-b_-f[:,1])*np.abs(1-c_-f[:,2])
    return o
def zacien(P,N):
    o=np.ones(len(P)); m_=max(.25,(hw if POZA!='siedzi' else .5)/.45)
    for d_,w_ in((.006,.5),(.014,.6),(.032,.7),(.070,.7)): d_=d_*m_; o=o*np.clip(.12+.88*(probka(P+N*d_)/d_*.62+.38),0,1)**w_
    return np.clip(o*1.12,.08,1)
def gladz(W,P,F,ile):                                   # rozmycie wag po siatce: miekkie stawy
    e=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); e=np.vstack([e,e[:,::-1]]); n_=len(P); st=np.maximum(np.bincount(e[:,0],minlength=n_),1); Q=(P-H0)/KX+C0
    k=np.clip(1-W[:,[i for n__,i in KI.items() if n__.startswith(('glowa','zuchwa','ucho','jezyk','ogon'))]].sum(1),0,1)*gl(.02,.10,P[:,2]/(hw if POZA!='siedzi' else .5)); k=(.55*k)[:,None]
    for _ in range(ile): W=W*(1-k)+k*np.stack([np.bincount(e[:,0],W[e[:,1],j],n_)/st for j in range(W.shape[1])],1)
    return W/W.sum(1,keepdims=True)
def gesto(i4,v):
    W=np.zeros((len(i4),len(KO)),np.float32); np.put_along_axis(W,i4.astype(int),v,1); return W
def cztery(W): i4=np.argsort(-W,1)[:,:4]; v=np.take_along_axis(W,i4,1); v[v<.02]=0; return i4.astype(np.uint8),(v/v.sum(1,keepdims=True)).astype(np.float32)
BIN=bytearray(); SP=dict(kosci=[dict(n=k[0],r=k[1],p=k[2]) for k in KO],siatki=[])
def dop(a): a=np.ascontiguousarray(a); o=len(BIN); BIN.extend(a.tobytes()); BIN.extend(b'\0'*(-len(BIN)%4)); return [o,a.size,a.dtype.name]
def dodaj(n,P,F,mt,w=None,kosc=None,N=None,uv=None):
    P=np.asarray(P,np.float32)
    if w is None: i=np.zeros((len(P),4),np.uint8); i[:,0]=KI[kosc]; v=np.zeros((len(P),4),np.float32); v[:,0]=1; w=(i,v)
    if N is None:
        N=np.zeros((len(P),3)); q=P[F]; fn=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); [np.add.at(N,F[:,k],fn) for k in range(3)]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
    d=dict(n=n,m=mt,p=dop(P),nr=dop(np.asarray(N,np.float32)),i=dop(np.asarray(F,np.uint32)),bi=dop(w[0]),bw=dop((w[1]*255+.5).astype(np.uint8)))
    if uv is not None: d['uv']=dop(np.asarray(uv,np.float32))
    SP['siatki'].append(d)
P0,Q0=siatka(0.); P,F=zmniejsz(P0,Q0,int(D.get('trojkaty',56000)),2); N=odch(P); print('CIALO',len(P),len(F))
PE,QE=siatka(D['dl']*.55); PE,FE=zmniejsz(PE,QE,9000,12); dodaj('obwiednia',PE,FE,'strefa',cztery(gladz(gesto(*wagi(PE,h*11)),PE,FE,5)))
# ---- siersc
NW=int(D.get('N',170000)); kc=regiony(P)[3] if 0 else None; q=P[F]; ar=np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1)/2; ce=q.mean(1)
def szum(P,f,sd):
    r=np.random.default_rng(sd); k=r.normal(size=(12,3))*f; o=r.uniform(0,6.28,(12,)); return np.sin(P@k.T+o).sum(1)/3.5
def regiony(P,Nn=None):
    """zwraca: dlugosc[m], uniesienie, kierunek, kolor, gestosc"""
    n=len(P); P_=P; X_,Y_,Z_=P.T; P=(P-H0)/KX+C0; x,y,z=P.T; ay=np.abs(y); s=np.sign(y+1e-9); i4,w4=wagi(P_,h*7); w=np.zeros((n,len(KO))); np.put_along_axis(w,i4.astype(int),w4.astype(float),1); W=lambda *b:sum(w[:,KI[k]] for k in KI if k.startswith(b))
    if EB in('zagiete','klapy','stojace','okragle'):
        bu=[b for b in BR if b[0].startswith('ucho') and b[1] in 'tk']; bg=[b for b in BR if b[0]=='glowa']; du=np.min([bryla(b,P_) for b in bu],0); dg=np.min([bryla(b,P_) for b in bg],0); uE=gl(-.0015*KX,.0045*KX,dg-du)*gl(.010*KX,.004*KX,du)*gl(-.002*KX,.004*KX,np.min([bryla(b,P_) for b in BR if not b[0].startswith(('ucho','glowa','zuchwa'))],0)-du); iu=KI['ucho2_l']; us_=sum(w[:,i] for n__,i in KI.items() if n__.startswith('ucho')); w=w*((1-uE)/np.maximum(1-us_,.02))[:,None]*(1-0) if False else w
        for n__,i in KI.items():
            if n__.startswith('ucho'): w[:,i]=0
        w=w/np.maximum(w.sum(1,keepdims=True),1e-3)*(1-uE)[:,None]; w[:,iu]=uE
    gW,uW,zW,sW,oW=W('glowa'),W('ucho'),W('zuchwa'),W('szyja'),W('ogon'); rW=W('ramie'); pW=W('przed'); lW=W('lapa','stopa')*gl(.17,.09,Z_/D.get('hw',.56))+W('palp','palt'); reszta=W('lapa','stopa','palp','palt')-lW; pW=pW+reszta; tW=W('klatka','kregoslup','miednica'); dW=W('udo','golen'); d_=D['dl']
    pysk=gW*gl(.232,.262,x); czolo=gW-pysk
    if D.get('ogon')=='dlugi':                          # kierunek i dlugosc wzdluz ogona (kita dluzsza ku koncowi)
        TQ=np.array(TA); dd=np.full(n,9.); OTK=np.zeros((n,3)); to=np.zeros(n)
        for i_ in range(3): v_=TQ[i_+1]-TQ[i_]; u_t=np.clip(((P_-TQ[i_])@v_)/(v_@v_),0,1); q_=np.linalg.norm(P_-TQ[i_]-u_t[:,None]*v_,axis=1); m_=q_<dd; dd=np.where(m_,q_,dd); OTK[m_]=v_/np.linalg.norm(v_); to=np.where(m_,(i_+u_t)/3,to)
        OGL=1+D.get('ogon_kita',0.)*(to-.35)
    else: OGL=1.
    L=(tW*1.0+sW*1.02+rW*.92+pW*.74+lW*D.get('lapki',.34)+dW*.88+oW*1.75*OGL+uW*1.25+czolo*.86+pysk*.62*D.get('dl_pysk',1.)+zW*D.get('dl_zuchwa',1.)*(.62 if DYSZ else .34 if FA else .22))*d_*(1+(D.get('dl_glowa',1.)-1)*np.clip(gW+zW+uW,0,1)); [0 for _ in(1,)]; L=L*(1+(D.get('dl_nogi',1.)-1)*np.clip(pW+dW*.6,0,1))*(1+(D.get('dl_ogon',1.)*(np.where(np.linalg.norm(P_-np.array(TA[3]),axis=1)<cw*.62,1.,.30) if D.get('ogon')=='pompon' else 1)-1)*oW)*(1+(D.get('dl_uszy',1.)-1)*uW)*(1+(D.get('dl_tulow',1.)-1)*tW)*(1+(D.get('dl_kryza',1.)-1)*sW)*(1+(D.get('dl_brzuch',1.)-1)*tW*gl(.5,.25,(Z_-D.get('hw',.9)+2*D.get('cd',.2))/(2*D.get('cd',.2))))
    pol_=(gW+zW)*gl(.045,.062,ay)*gl(.215,.180,x)*gl(.835,.800,z); L*=1+(D.get('dl_polik',1.)-1)*pol_
    fo=np.full(n,9.); xo=np.zeros(n)
    for q in(1,-1): a_,b_=migdal(P,q); b_=np.where(a_>-.2*OC[3],b_,9.); xo=np.where(b_<fo,a_,xo); fo=np.minimum(fo,b_)
    fo=fo*.0140/OC[3]; oko=np.min([np.linalg.norm(P-a3(OC[0]+.0095*math.cos(OC[4]),(OC[1]+.0015)*q,OC[2]),axis=1) for q in(1,-1)],0)*.0140/OC[3]; L*=G_.get('oko_kr',.13)+(1-G_.get('oko_kr',.13))*gl(.0005,.034*G_.get('oko_fut',1.),fo); nos=np.linalg.norm(P-a3(NX,0,NZ),axis=1)/NS; L*=G_.get('nos_min',.17)+(1-G_.get('nos_min',.17))*gl(.018,G_.get('nos_l',.052),nos); L=np.where((ay<.020)&(x>.25)&(z>.785),L*G_.get('grzbiet_kufy',.45),L)
    L*=np.where(lW>.5,.55+.45*gl(.005,.045,Z_),1); L*=1+.35*pysk*gl(.775,.752,z)*gl(.018,.034,ay); L*=1-(.42*gl(.032,.018,ay)*gl(.25,.275,x)*gl(.778,.762,z)*gl(.738,.744,z) if DYSZ else 0)
    L*=1-G_.get('brew_kr',0.)*np.exp(-((ay-OC[1]-.002)/.021)**2)*gl(OC[2]-.004,OC[2]+.006,z)*gl(OC[2]+.050,OC[2]+.022,z)*gl(.195,.215,x)*gW      # brew: przykrywa gore oka, nie zrenice
    zl_=.742-(x-.2)*.10; L*=1-(.62*gl(.022,.007,z-zl_)*(z>zl_)*gl(.215,.235,x)*gl(.046,.036,ay) if DYSZ else 0)       # wlosy nad szpara pyska krotkie: nie zwisaja do srodka
    if 'szp' in G_: L=np.where((z>zl_)&(x>.222)&(gW>.3),np.minimum(L,.005+1.10*np.maximum(z-zl_,0)*KX),L)      # kosmyki warg koncza sie na linii pyska
    g=np.zeros((n,3)); g+=tW[:,None]*(np.stack([-.55-.2*gl(.0,-.2,x),s*.18*gl(0,.1,ay),-.75+0*x],1) if POZA=='siedzi' else np.stack([-.85+0*x,s*.45*gl(.0,.5,np.abs(Y_)/cw)*gl(-.2,.6,(Z_-hw+cd)/cd),-.18-.55*gl(.2,.95,np.abs(Y_)/cw)],1))+sW[:,None]*np.stack([-.25+0*x,s*.15,-1+0*x],1)+(rW+pW+dW)[:,None]*np.stack([-.10-.25*dW,s*.05,-1+0*x],1)+lW[:,None]*np.stack([.55+0*x,s*0,-.8+0*x],1)
    r=P-a3(.300,0,.835); r/=np.linalg.norm(r,axis=1,keepdims=True); g+=czolo[:,None]*(r*a3(1,1.35,.9)+np.stack([0*x,s*.35*gl(.02,.06,ay),-.45*gl(.80,.76,z)],1)); g+=pysk[:,None]*np.stack([-.28+0*x,s*.75*gl(0,.022,ay),-.55-.6*gl(.785,.76,z)],1)+zW[:,None]*np.stack([.12-G_.get('broda_tyl',0.)+0*x,s*(.12+.4*G_.get('broda_tyl',0.)),-1+0*x],1)+uW[:,None]*(np.stack([-.05+0*x,s*.10,-1+0*x],1) if EB=='wiszace' else np.stack([-.15+0*x,s*.22,1+0*x],1) if EB in('stojace','okragle') else np.stack([-.05+0*x,s*.1,-1+0*x],1))
    e_=np.stack([0*x-.35,s*(ay-OC[1]),z-OC[2]],1); e_/=np.linalg.norm(e_,axis=1,keepdims=True); be=(gl(.022,.004,fo)*gW)[:,None]; g=g*(1-be)+e_*1.2*be
    ot=np.array(TA[3])-np.array(TA[0]) if D.get('ogon')!='zawiniety' else a3(-.3,0,.6); ot/=np.linalg.norm(ot); ot=np.broadcast_to(ot,(n,3))
    if D.get('ogon')=='sierp': i_=np.argmin(np.linalg.norm(P_[:,None]-OGP[None,:-1],axis=2),axis=1) if n<60000 else np.concatenate([np.argmin(np.linalg.norm(b_[:,None]-OGP[None,:-1],axis=2),axis=1) for b_ in np.array_split(P_,n//40000+1)]); ot=(OGP[1:]-OGP[:-1])[i_]; ot=ot/np.linalg.norm(ot,axis=1,keepdims=True)
    if D.get('ogon')=='dlugi': ot=OTK
    g+=oW[:,None]*(ot+a3(0,0,-.25*D.get('ogon_op',1.)))
    PED=uW*gl(.842+.070*UL,.842+.090*UL,z)*(D.get('ucho_pedz',0.)>0)      # pedzelki na czubkach uszu: wlos stoi w gore i lekko na zewnatrz
    g=g*(1-PED[:,None])+np.stack([-.25+0*x,s*.30,1.+0*x],1)*1.5*PED[:,None]
    U=(tW*.62+sW*.55+rW*.58+pW*.60+lW*.36+dW*.62+oW*D.get('ogon_u',.42)+uW*D.get('ucho_u',.34)+czolo*.78+pysk*.46+zW*.40)*D.get('puch',1.)
    U*=1-.55*gl(.02,.0,fo)
    k={a:np.array(b) for a,b in D['kolor'].items()}; c=np.outer(tW+dW+rW,k['tulow'])+np.outer(sW,k['szyja'])+np.outer(pW,k['nogi'])+np.outer(lW,k['lapy'])+np.outer(oW,k['ogon'])+np.outer(uW,k['uszy'])+np.outer(czolo,k['czolo'])+np.outer(pysk+zW,k['pysk'])
    b=(gl(.0,.10,X_)*gl(.10,.05,np.abs(Y_)) if POZA=='siedzi' else gl(bl*.42,bl*.58,X_+.3*(hw-cd-Z_))*gl(cw*.95,cw*.5,np.abs(Y_)))*(tW+sW); c=c*(1-b[:,None]*.6)+k['piers']*b[:,None]*.6; b=(gl(.62,.5,Z_)*gl(-.02,-.12,X_+.35*(Z_-.3)) if POZA=='siedzi' else gl(hw-cd*.7,hw-cd*.2,Z_))*tW; c=c*(1-b[:,None]*.35)+k['grzbiet']*b[:,None]*.35
    c0=c; c=c if ID not in WZORY else WZORY[ID](dict(c=c,x=x,y=y,z=z,ay=ay,X=X_,Y=Y_,Z=Z_,tW=tW,sW=sW,gW=gW,uW=uW,zW=zW,oW=oW,rW=rW,pW=pW,lW=lW,dW=dW,pysk=pysk,czolo=czolo,oko=oko,k=k,hw=D.get('hw',.9),bl=D.get('bl',.4),cw=D.get('cw',.1),cd=D.get('cd',.1),hd=np.clip((gW+zW)*1.6-.3,0,1),gl=gl,sz=szum,P=P_,Ph=P,TA=TA,NX=NX))
    c=c*(1-.85*PED[:,None])
    c=np.clip(c,0,1)**D.get('kg',1.12)*.985+.006                 # barwy z portretow sa juz oswietlone: albedo ciemniejsze
    c=c*(1-.45*palce(P_)[:,None]); c=c*(1-.30*gl(.050,.018,oko)*D.get('lzy',1.))[:,None]
    ge=np.ones(n); ge*=np.where(Z_<.006*min(1,D.get('hw',.9)/.3),0,1); ge*=np.where(fo<.0011,0,1)*(1+D.get('oko_ge',1.5)*gl(.02,.004,fo)); us_=usta(P) if not DYSZ else 0*x; ge*=np.where(us_>.55,0,1); ge*=np.where(nos<.0165,0,1); ge*=np.where((np.abs(z-(.742-(x-.2)*.10))<.0062+.004*(z<.742))&(x>.224)&(ay<(SZP+.002*('szp' in G_))*KU),0 if DYSZ else 1,1); ge*=1+1.3*(gW+zW)+D.get('ucho_ge',.5)*uW+.5*lW+D.get('ogon_g',1.6)*oW
    if not DYSZ: c=c*(1-.88*np.clip(us_*1.2,0,1))[:,None]; L=L*(1-.6*gl(.05,.5,us_))
    if Nn is not None and EB in('stojace','okragle','zagiete','klapy'):
        so_=srodek_ucha(P); L=L*(1+D.get('ucho_brzeg',.45)*uW*gl(.0,.25,so_)*gl(.85,.4,so_)); wn=np.clip(uW*1.3-.3,0,1)*gl(.10,.45,Nn[:,0])*so_; sk=np.array(D.get('ucho_sk',(.40,.25,.205))); uk_=D.get('ucho_krycie',.60); c=c*(1-wn[:,None]*uk_)+sk*wn[:,None]*uk_; ge*=1-wn*D.get('ucho_lys',.40); L=L*(1+D.get('ucho_kep',.80)*wn*(EB=='stojace')*gl(.93,.87,z)); L=L*(1+D.get('ucho_pedz',0.)*uW*gl(.842+.080*UL,.842+.100*UL,z))
        if EB=='okragle': ge*=1-.6*np.clip(uW*1.3-.3,0,1)
    return L,U,g,c,ge
WC=gladz(gesto(*wagi(P)),P,F,int(D.get('gladz',26))); AOC=zacien(P,N); dodaj('cialo',P,F,'skora',cztery(WC),N=N,uv=None); SP['siatki'][-1]['ao']=dop((AOC*255).astype(np.uint8)); kc=regiony(P,N)[3]; Q=(P-H0)/KX+C0; k_=gl(.0135,.0112,np.abs(Q[:,2]-(.742-(Q[:,0]-.2)*.10)))*gl(.215,.235,Q[:,0])*gl((SZP+.004)*KU,(SZP-.004)*KU,np.abs(Q[:,1])) if DYSZ else np.zeros(len(P)); kc=kc*(1-k_[:,None])+a3(.035,.014,.014)*k_[:,None]; SP['siatki'][-1]['k']=dop((np.clip(kc,0,1)**(1/2.2)*255).astype(np.uint8)); fN=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); fN/=np.maximum(np.linalg.norm(fN,axis=1,keepdims=True),1e-12); L,U,g,c,ge=regiony(ce,fN); pr=ar*ge; pr/=pr.sum(); fi=rng.choice(len(F),NW,p=pr); r1,r2=np.sqrt(rng.random(NW)),rng.random(NW); bar=np.stack([1-r1,r1*(1-r2),r1*r2],1); R=(q[fi]*bar[...,None]).sum(1); Nr=(N[F[fi]]*bar[...,None]).sum(1); Nr/=np.linalg.norm(Nr,axis=1,keepdims=True)
L,U,g,c,ge=regiony(R,Nr); ok=ge>0; idx=np.nonzero(ok)[0]; WH=(WC[F[fi[idx]]]*bar[idx][...,None]).sum(1); AOH=(AOC[F[fi[idx]]]*bar[idx]).sum(1); R,Nr,L,U,g,c=[v[idx] for v in(R,Nr,L,U,g,c)]; NW=len(R)
if 'szkic' in A: NW=min(NW,1500); R,Nr,L,U,g,c,WH,AOH=[v[:NW] for v in(R,Nr,L,U,g,c,WH,AOH)]
import futro,kolej
SZ=.9/D.get('hw',.9)**.8; SKF=min(1.,D.get('hw',.5)/.5)**.55; FP=D.get('futro',{}); mW=lambda *b:sum(WH[:,KI[k]] for k in KI if k.startswith(b)); gM,uM,oM=np.clip(mW('glowa','zuchwa'),0,1),np.clip(mW('ucho'),0,1),np.clip(mW('ogon'),0,1); noM=np.clip(mW('przed','lapa','stopa','palp','palt','golen'),0,1); Qg=(R-H0)/KX+C0; pyM=gM*gl(.215,.245,Qg[:,0])
rg=lambda k,b:FP.get(k,b); am_=FP.get('am',.17)*(1-gM*(1-rg('am_g',.8)))*(1-pyM*(1-rg('am_p',.35)))*(1-uM*(1-rg('am_u',1.)))*(1-noM*(1-rg('am_n',.75)))*(1-oM*(1-rg('am_o',.65))); la_=FP.get('lam',.026)*(1-gM*(1-rg('lam_g',.8)))*(1-uM*(1-rg('lam_u',1.2)))*(1-noM*(1-rg('lam_n',.8)))*(1-oM*(1-rg('lam_o',1.4)))
od_=np.clip(L*FP.get('kos',.19),FP.get('kos_min',.0030),FP.get('kos_max',.0085))*(1-pyM*(1-rg('kos_p',.7)))
W_=futro.uloz(R,Nr,dict(L=L,U=U,g=g,fala=la_,am=am_,odst=od_,wisi=np.maximum(uM*FP.get('wisi_u',.6)*(EB in('wiszace','klapy')),np.maximum(pyM,np.clip(mW('zuchwa'),0,1))*FP.get('wisi_p',0)),luz=pyM*.25+noM*FP.get('luz_n',.15)+oM*FP.get('luz_o',0.),roz=(1-.8*oM)*(1-rg('roz_u',0.)*uM),wys=1-.65*gM,wir=FP.get('wir',0.)*(1-.75*gM)*(1-.6*uM)*(1-oM)*(1-.5*noM)*(1+.9*np.clip(mW('udo'),0,1))),probka,SKF,FP,rng,int(FP.get('seg',9)))
lok=W_['lok']; ls=W_['s4']; ls[:,0]=(ls[:,0]*.5+.5*szum(W_['Gp'],14*SZ,31))%1.; AO4=futro.ao(W_['X'],probka,SKF,FP); AO4=AO4+(1-AO4)*(np.clip(gM,0,1)*FP.get('ao_g',0.))[:,None]
c=regiony(R+g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-6)*(L*((.55*(ls[lok,2]-.5)+.75*(rng.random(NW)-.5))*D.get('plamy',1.2)))[:,None],Nr)[3]
c=c*(1+.06*szum(R,16*SZ,9)+FP.get('tony',.20)*(ls[lok,2]-.5)+FP.get('tonp',0.)*(W_['pt']-.5)+FP.get('tonw',.07)*rng.normal(size=NW))[:,None]; ru=(ls[lok,1]-.5)*FP.get('rudy',.10)+.05*szum(R,9*SZ,17); c=c*np.stack([1+ru*.25,1-ru*.25,1-ru*1.1],1); SP['rl']=float(od_.mean())
bi,bw=cztery(WH); X_=W_['X'][:,1:]-R[:,None]; X_=np.stack([X_[...,0],X_[...,2],-X_[...,1]],-1); Ls=np.maximum(np.abs(X_).max((1,2)),1e-5); qk=((X_/Ls[:,None,None]+1)*511.5+.5).astype(np.uint32).clip(0,1023); pk=qk[...,0]|qk[...,1]<<10|qk[...,2]<<20
SP['wlosy']=dict(n=NW,seg=X_.shape[1],pk=dop(pk.astype(np.uint32)),ls=dop(Ls.astype(np.float32)),ao4=dop((np.clip(AO4,0,1)*255).astype(np.uint8)),p=dop(R.astype(np.float32)),nr=dop((Nr*127).round().astype(np.int8)),d=dop((W_['dc']*20000).clip(-32000,32000).astype(np.int16)),L=dop(L.astype(np.float32)),k=dop((np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8)),s=dop((ls[lok]*255).astype(np.uint8)),bi=dop(bi),bw=dop((bw*255+.5).astype(np.uint8)))
print('WLOSY',NW,'dl sr',L.mean())
# ---- oczy, powieki, nos, jezyk, pazury, obroza
def kula(c,r,n=20,m=14,sk=(1,1,1)):
    V=[];U_=[]
    for i in range(m+1):
        for j in range(n+1): t=i/m*math.pi; f=j/n*2*math.pi; V.append((c[0]+r*sk[0]*math.cos(t),c[1]+r*sk[1]*math.sin(t)*math.cos(f),c[2]+r*sk[2]*math.sin(t)*math.sin(f))); U_.append((.5+t/math.pi*math.cos(f),.5+t/math.pi*math.sin(f)))   # biegun = +x
    F_=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1) for i in range(m) for j in range(n)]+[(i*(n+1)+j,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(m) for j in range(n)]; return np.array(V),np.array(F_)[:,::-1],np.array(U_)
SP['oczy']=[]
for s in(1,-1):
    ce_=a3(OC[0],OC[1]*s,OC[2]); a=OC[4]*s; V,F_,u_=kula((0,0,0),OC[3],28,18); Rz=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); V=gh(V@Rz.T+ce_); dodaj('oko',V,F_,'oko',kosc='oko_l' if s>0 else 'oko_p',uv=u_); SP['oczy'].append([*gh(ce_).tolist(),a])
    # powieka: ciemny pierscien
    V=[];F_=[];nn,mm=44,8; rO=OC[3]*(LB+.985)/2
    for i in range(nn):
        t=i/nn*2*math.pi; yy=math.cos(t)*OC[3]*OT[0]; zz=math.copysign(abs(math.sin(t))**1.5,math.sin(t))*OC[3]*(OT[1] if math.sin(t)>0 else OT[2])+yy*SK; x_=math.sqrt(max(0,rO*rO-min(rO*rO,yy*yy+zz*zz))); er=np.array([0,math.cos(t),math.sin(t)])
        for j in range(mm): f=j/mm*2*math.pi; V.append(np.array([x_,yy*s,zz])+(er*a3(1,s,1)*math.cos(f)*.105+np.array([1,0,0])*math.sin(f)*.075)*OC[3])
        for j in range(mm): a_,b_=i*mm+j,i*mm+(j+1)%mm; c_,d__=((i+1)%nn)*mm+j,((i+1)%nn)*mm+(j+1)%mm; F_+=[(a_,b_,d__),(a_,d__,c_)]
    dodaj('powieka',gh(np.array(V)@Rz.T+ce_),np.array(F_)[:,::-1] if s>0 else np.array(F_),'powieka',kosc='glowa')
kol_pow=np.array(D['powieka_k']) if 'powieka_k' in D else np.array(D['kolor']['czolo'])*.42
def dod_k(n,V,F_,mt,kosc,k): dodaj(n,V,F_,mt,kosc=kosc); SP['siatki'][-1]['k']=dop((np.clip(np.ones((len(V),1))*np.array(k),0,1)**(1/2.2)*255).astype(np.uint8))
def elipsoida(c,r,n=14,m=9): V,F_,_=kula((0,0,0),1.,n,m); return V*np.array(r)+np.array(c),F_
def kiel(p0,ku,dl,gr_,n=8,m=6,sz=1.):                   # zab: zaokraglony stozek lekko wygiety do tylu
    V=[];F_=[]
    for i in range(m+1):
        t=i/m; r_=gr_*(1-t**1.8)**.8+gr_*.04; c_=np.array(p0)+np.array(ku)*dl*t+a3(-.18*dl*t*t,0,0)
        for j in range(n): a_=j/n*6.2832; V.append(c_+a3(math.cos(a_)*r_,math.sin(a_)*r_*sz,0))
    for i in range(m):
        for j in range(n): F_+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n),(i*n+j,(i+1)*n+(j+1)%n,(i+1)*n+j)]
    return np.array(V),np.array(F_)
for s,q in((1,'l'),(-1,'p')):
    ce_=a3(OC[0],OC[1]*s,OC[2]); a=OC[4]*s; Rz=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); V=[];F_=[]; na,nb=16,12
    for i in range(nb+1):
        fi_=math.radians(44+118*i/nb)
        for j in range(na+1): th=math.pi*(.04+.92*j/na); r_=OC[3]*(1.030+.012*(i==0)*0); V.append((r_*math.sin(th)*math.cos(fi_),r_*math.cos(th)*s,r_*math.sin(th)*math.sin(fi_)))
    for i in range(nb):
        for j in range(na): a_=i*(na+1)+j; F_+=[(a_,a_+1,a_+na+2),(a_,a_+na+2,a_+na+1)]
    F_=np.array(F_); gdz=np.linalg.norm(P-gh(ce_),axis=1)/(OC[3]*KX); kol_=np.median(kc[np.argsort(np.abs(gdz-1.42)+9*(P[:,2]<gh(ce_)[2]))[:80]],axis=0)*.52; dod_k('powieka_g',gh(np.array(V)@Rz.T+ce_),F_ if s>0 else F_[:,::-1],'powieka_g','pow_'+q,kol_)
    rp=np.random.default_rng(41); nw=850; hf=np.radians(rp.uniform(47,162,nw)); ht=np.pi*rp.uniform(.05,.95,nw); hd=rp.uniform(.20,.34,nw)*G_.get('pow_dl',1.); hb=rp.normal(0,.07,nw)-(ht-np.pi/2)*.10; hw_=rp.uniform(.020,.034,nw)*1.1; hk=rp.uniform(.80,1.45,nw)     # wloski na powiece: leza ku jej brzegowi
    rz=np.arange(nw)<70; hf[rz]=np.radians(rp.uniform(43.5,46,70)); hd[rz]=rp.uniform(.16,.26,70); hk[rz]=.16; hw_[rz]=.020                                                                                                           # rzesy na brzegu
    kul=lambda t,f,r_: np.stack([r_*np.sin(t)*np.cos(f),r_*np.cos(t)*s,r_*np.sin(t)*np.sin(f)],1)*OC[3]
    HV=[];HN=[];HK=[]
    for u_,sz_ in((0.,1.),(.5,.85),(1.,.12)):
        for z_ in(-1,1): HV.append(kul(ht+hb*u_+z_*hw_*sz_/np.maximum(np.sin(ht),.2),hf-hd*u_,1.031+(.020+.045*u_)*(u_>0)+rz*.10*u_)); HN.append(kul(ht,hf-hd*u_*.6,1.)/OC[3]); HK.append(np.clip(kol_[None]*1.55*(hk*(.62+.45*u_))[:,None],0,1))
    b_=np.arange(nw); HF=np.concatenate([np.stack(t_f,1) for i_ in(0,1) for t_f in((b_+2*i_*nw,b_+(2*i_+1)*nw,b_+(2*i_+3)*nw),(b_+2*i_*nw,b_+(2*i_+3)*nw,b_+(2*i_+2)*nw))]); HV=np.concatenate(HV); HN=np.concatenate(HN); q3=HV[HF]; zl=(np.cross(q3[:,1]-q3[:,0],q3[:,2]-q3[:,0])*HN[HF[:,0]]).sum(1)<0; HF[zl]=HF[zl][:,::-1]
    dodaj('powieka_g',gh(HV@Rz.T+ce_),HF,'powieka_g',kosc='pow_'+q,N=(gh(HN@Rz.T)-gh(np.zeros((1,3))))/KX); SP['siatki'][-1]['k']=dop((np.concatenate(HK)**(1/2.2)*255).astype(np.uint8))
    w_=OC[3]*OT[0]; V,F_=elipsoida((math.sqrt(max(0,1-(OT[0]*.90)**2))*OC[3]*.975,-w_*.90*s,-w_*.90*SK-OC[3]*.03),(OC[3]*.13,OC[3]*.17,OC[3]*.15)); dod_k('blona',gh(V@Rz.T+ce_),F_,'blona','glowa',(.20,.075,.065))
if DYSZ:
    ZB=G_.get('zeby',1.); zz=lambda x_:.742-(x_-.2)*.10; xk=NX-.030; wy=.0135*PW
    for s in(1,-1):
        V,F_=kiel((xk-.002,wy*.92*s,zz(xk)-.0085),(.05,.12*s,1.),.0120,.0030); dodaj('zab',gh((V-V[0])*np.array((.80,.80,.46))*ZB+V[0]),F_,'zab',kosc='zuchwa'); V,F_=kiel((xk-.007,wy*1.12*s,zz(xk)+.0095),(.05,.10*s,-1.),.0135,.0033); dodaj('zab',gh((V-V[0])*np.array((.80,.80,.46))*ZB+V[0]),F_[:,::-1],'zab',kosc='glowa')
        for i in range(3): V,F_=kiel((xk+.0075-.0022*i*i*.6,(.0018+.0034*i)*s,zz(xk)-.0080),(.10,0,1.),.0052,.0019,sz=.9); dodaj('zab',gh((V-V[0])*np.array((.95,.95,.38))*ZB+V[0]),F_,'zab',kosc='zuchwa'); V,F_=kiel((xk+.0085-.0020*i*i*.6,(.0020+.0038*i)*s,zz(xk)+.0090),(.10,0,-1.),.0050,.0021,sz=.9); dodaj('zab',gh((V-V[0])*np.array((.95,.95,.24))*ZB+V[0]),F_[:,::-1],'zab',kosc='glowa')
        for i in range(4): x_=xk-.016-.011*i; V,F_=kiel((x_,(wy*1.10+.0022*i)*s,zz(x_)-.0085),(.0,.06*s,1.),.0062+.0008*i,.0042,sz=.55); dodaj('zab',gh((V-V[0])*np.array((.95,.95,.38))*ZB+V[0]),F_,'zab',kosc='zuchwa'); V,F_=kiel((x_-.004,(wy*1.30+.0024*i)*s,zz(x_)+.0095),(.0,.04*s,-1.),.0068+.0008*i,.0046,sz=.55); dodaj('zab',gh((V-V[0])*np.array((.95,.95,.24))*ZB+V[0]),F_[:,::-1],'zab',kosc='glowa')
    for kosc_,dz_,sg in(('zuchwa',-.0088,1),('glowa',.0098,-1)):                                                      # dziasla: luk pod zebami
        sc_=[(xk+.0070,0),(xk+.0062,.0055),(xk+.0020,.0105),(xk-.004,wy*1.05),(xk-.018,wy*1.18),(xk-.034,wy*1.30),(xk-.050,wy*1.42)]; L_=[(x_,-y_) for x_,y_ in sc_[:0:-1]]+sc_; V=[];F_=[]; n_=8
        for i,(x_,y_) in enumerate(L_):
            t0=np.array(L_[min(i+1,len(L_)-1)])-np.array(L_[max(i-1,0)]); t0/=np.linalg.norm(t0); nn_=a3(t0[1],-t0[0],0)
            for j in range(n_): a_=j/n_*6.2832; V.append(a3(x_,y_,zz(x_)+dz_)*a3(1,1 if sg>0 else .86,1)+a3(0 if sg>0 else -.0060,0,0)+nn_*math.cos(a_)*.0036+a3(0,0,math.sin(a_)*.0030))
        for i in range(len(L_)-1):
            for j in range(n_): F_+=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_),(i*n_+j,(i+1)*n_+(j+1)%n_,(i+1)*n_+j)]
        dod_k('dziaslo',gh(np.array(V)),np.array(F_),'dziaslo',kosc_,G_.get('warga_k',(.15,.050,.048)))
    if 'szp' in G_:                                                                                                   # dno pyska: bez niego z profilu widac na wylot pod jezykiem
        xs_,xd_=.236,NX-.036; V,F_=elipsoida(((xs_+xd_)/2,0,zz((xs_+xd_)/2)-.0075),((xd_-xs_)/2+.008,wy*1.05,.0085)); V=np.array(V); V[:,2]-=(V[:,0]-(xs_+xd_)/2)*.10; dod_k('dziaslo',gh(V),F_,'dziaslo','zuchwa',(.030,.012,.012))
def nosf(P):
    Q=(P-a3(NX,0,NZ))/NS; d=elip(Q,(0,0,.002),(.0175,.0215,.0150)); d2=elip(Q,(.001,0,-.0095),(.0115,.0095,.0100)); k=.008; h_=np.maximum(k-np.abs(d-d2),0)/k; d=np.minimum(d,d2)-h_*h_*k*.25
    ay=np.abs(Q[:,1]); q=stozek(np.stack([Q[:,0],ay,Q[:,2]],1),(.020,.0085,.0005),(.006,.0085,.002),.0042,.003); q2=stozek(np.stack([Q[:,0],ay,Q[:,2]],1),(.018,.010,-.001),(.008,.0190,-.004),.0024,.002); d=np.maximum(d,-np.minimum(q,q2)); q=np.maximum(np.abs(Q[:,1])-.0009,np.maximum(.010-Q[:,0],Q[:,2]-.001)); d=np.maximum(d,-q)
    return d*NS
hh=.0009*NS; l2=a3(NX-.022*NS,-.027*NS,NZ-.028*NS); m2=(np.array([.048,.054,.050])*NS/hh).astype(int); G2=np.stack(np.meshgrid(*[l2[i]+hh*np.arange(m2[i]) for i in range(3)],indexing='ij'),-1).reshape(-1,3); g2=openvdb.FloatGrid(1.); g2.copyFromArray(np.clip(nosf(G2)/NS,-.01,.01).reshape(m2).astype(np.float32)); g2.background=.01; p2,q2_=g2.convertToQuads(0.); p2,f2=zmniejsz(p2*hh+l2,q2_,7000,5); Qn=(p2-a3(NX,0,NZ))/NS; Qa=np.stack([Qn[:,0],np.abs(Qn[:,1]),Qn[:,2]],1); dn=np.minimum(stozek(Qa,(.020,.0085,.0005),(.006,.0085,.002),.0042,.003),stozek(Qa,(.018,.010,-.001),(.008,.0190,-.004),.0024,.002)); dn=np.minimum(dn,np.maximum(np.abs(Qn[:,1])-.0012,.010-Qn[:,0])); kn=(np.clip(.20+.80*gl(.0002,.0022,dn),0,1)[:,None]**(1/2.2)*255*np.ones((1,3))).astype(np.uint8); dodaj('nos',gh(p2),f2,'nos_k',kosc='glowa'); SP['siatki'][-1]['k']=dop(kn)
V=[];U_=[];nu,nv=26,14; wj=[]
for i in range(nu+1):
    t=i/nu; cx=.235+(mx(.318)+G_.get('jez_dl',.034)-.235)*t; cz=.7432+G_.get('jez_z',0.)-(cx-.235)*.13+.002*math.sin(t*2.2)-.030*max(0,t-.70)**1.4*2.6; hw=.0215*(.70+.25*min(1,t*2)-.05*t)*math.sqrt(max(0,1-max(0,(t-.66)/.34)**2.2))*G_.get('jez',1.); 
    for j in range(2*nv):
        f=j/(2*nv)*2*math.pi; yy=math.cos(f)*hw; th=G_.get('jez_gr',.0048)*math.sqrt(max(.02,1-max(0,(t-.8)/.2)**3)); zz=math.sin(f)*th; zz+=.0018*(abs(math.cos(f))**2)*1.0-(.0024*math.exp(-(yy/.0032)**2) if math.sin(f)>0 else 0); V.append((cx,yy+.004*t,cz+zz)); U_.append((t*2,math.cos(f)*.5+.5)); wj.append(t)
F_=[]; n2=2*nv
for i in range(nu):
    for j in range(n2): a_,b_,c_,d_2=i*n2+j,i*n2+(j+1)%n2,(i+1)*n2+j,(i+1)*n2+(j+1)%n2; F_+=[(a_,b_,d_2),(a_,d_2,c_)]
wj=np.array(wj); b4=np.zeros((len(V),4),np.uint8); b4[:,0]=KI['zuchwa']; b4[:,1]=KI['jezyk']; b4[:,2]=KI['jezyk2']; w4=np.zeros((len(V),4),np.float32); k1=gl(.05,.35,wj); k2=gl(.58,.84,wj); w4[:,0]=1-k1; w4[:,1]=k1*(1-k2); w4[:,2]=k1*k2; DYSZ and dodaj('jezyk',gh(np.array(V)),np.array(F_),'jezyk',(b4,w4),uv=U_)
for kosc_,bx,by in PZ:                                  # pazury
    V=[];F_=[]; n_=8
    for i in range(6):
        t=i/5; cx=bx+(-.003+.0125*t*D.get('pazur_dl',1.))*FS; cz=(.0195-.0030*t-.0095*t*t)*FS; r_=(.0040*(1-t)**.5+.0005)*FS
        for j in range(n_): a=j/n_*6.283; V.append((cx+math.sin(a)*r_*.3*t,by+math.cos(a)*r_*.8,max(.0006,cz+math.sin(a)*r_)))
    for i in range(5):
        for j in range(n_): F_+=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_),(i*n_+j,(i+1)*n_+(j+1)%n_,(i+1)*n_+j)]
    dodaj('pazur',V,np.array(F_),'pazur',kosc=kosc_)
if G_.get('wasy'):
    V=[];F_=[]
    for s in(1,-1):
        for i in range(16):
            r_=np.random.default_rng(i*2+(s>0)); p0=a3(mx(.300)-r_.uniform(0,.014),(.016+.012*PW*r_.random())*s,.768-r_.uniform(0,.014)); d=a3(r_.uniform(-.35,.55),s*1.0,r_.uniform(-.30,.38)); d/=np.linalg.norm(d); L_=G_['wasy']*r_.uniform(.6,1.1); b0=len(V)
            for j in range(7):
                t=j/6; q=p0+d*L_*t+a3(-.25*t*t,0,-.22*t*t)*L_; w_=.00055*(1-t)+.00008
                for a in range(3): V.append(gh(q+a3(math.cos(a*2.094)*w_,0,math.sin(a*2.094)*w_)))
            for j in range(6):
                for a in range(3): p_,q_,r1_,r2_=b0+j*3+a,b0+j*3+(a+1)%3,b0+j*3+3+a,b0+j*3+3+(a+1)%3; F_+=[(p_,q_,r2_),(p_,r2_,r1_)]
    dodaj('wasy',V,np.array(F_),'wasy',kosc='glowa')
def pas(c,ax,r,b,g_,mt,kosc):                           # obroza dopasowana do szyi
    ax=np.array(ax)/np.linalg.norm(ax); u=np.cross(ax,[0,1,0]); u/=np.linalg.norm(u); v=np.cross(ax,u); V=[];F_=[]; n_=64
    for i in range(n_):
        a=i/n_*6.283; d=u*math.cos(a)+v*math.sin(a); t=np.linspace(.004,.2,120); s_=sdf(np.array(c)+d*t[:,None]); r_=t[np.argmax(s_>0)]+r; 
        for o,h_ in((0,-b),(g_,-b*.9),(g_,b*.9),(0,b)): V.append(np.array(c)+d*(r_+o)+ax*h_)
        for j in range(4): a_,b_,c_,d_2=i*4+j,i*4+(j+1)%4,((i+1)%n_)*4+j,((i+1)%n_)*4+(j+1)%4; F_+=[(a_,b_,d_2),(a_,d_2,c_)]
    dodaj('obroza',V,np.array(F_)[:,::-1],mt,kosc=kosc)
if POZA=='siedzi' and D.get('obroza'): pas((.080,0,.612),(.45,0,.90),.016,.0125,.003,'obroza','szyja')
elif D.get('obroza'): q_=S0*.42+gh(C0)*.58; pas(q_-a3(0,0,.01),H0-S0,D['dl']*.35,.010*KX,.0025,'obroza','szyja')
# ---- strefy strzyzenia: srodek, osie, polosie
ST=[]
def strefa(n,c,a,b,r): a=np.array(a,float); a/=np.linalg.norm(a); b=np.array(b,float); b-=a*(a@b); b/=np.linalg.norm(b); ST.append(dict(n=n,c=t_(c),a=t_(a),b=t_(b),r=list(map(float,r))))
if POZA=='siedzi':
    ax_=a3(.30,0,.38)
    for s,q in((1,'l'),(-1,'p')): strefa('bok_'+q,(-.10,.12*s,.40),ax_,(.8,0,-.6),(.175,.085,.075)); strefa('zad_'+q,(-.22,.12*s,.19),(1,0,.1),(0,0,1),(.13,.11,.10)); strefa('noga_'+q,(.08,.10*s,.20),(0,0,1),(1,0,0),(.13,.075,.055)); strefa('lapa_'+q,(.13,.10*s,.045),(1,0,0),(0,0,1),(.09,.05,.055)); strefa('ucho_'+q,gh((.16,.125*s,.745)),(0,0,1),(1,0,0),(.10*KX,.06*KX,.045*KX))
    strefa('grzbiet',(-.17,0,.45),ax_,(0,1,0),(.24,.075,.09)); strefa('klatka',(.13,0,.44),(0,0,1),(0,1,0),(.15,.11,.09)); strefa('kark',(.0,0,.62),(.4,0,.9),(0,1,0),(.09,.09,.07)); strefa('czolo',gh((.17,0,.86)),(1,0,0),(0,1,0),(.085,.075,.05)); strefa('pysk',gh((.29,0,.75)),(1,0,0),(0,0,1),(.07,.06,.07)); strefa('ogon',(-.50,.03,.13),(1,0,-.2),(0,0,1),(.17,.09,.09))
else:
    for s,q in((1,'l'),(-1,'p')): strefa('bok_'+q,(0,cw*.95*s,hw-cd*1.05),(1,0,0),(0,0,1),(bl*.40,cd*.80,cw*.6)); strefa('zad_'+q,(-bl*.44,cw*.85*s,hw-cd*1.35),(0,0,1),(1,0,0),(cd*1.15,bl*.22,cw*.75)); strefa('noga_'+q,(bl*.40,rs_*s,hw*.36),(0,0,1),(1,0,0),(hw*.20,cw*.6,cw*.5)); strefa('noga_t_'+q,(-bl*.52,rs_*s,hw*.28),(0,0,1),(1,0,0),(hw*.16,cw*.75,cw*.5)); strefa('ucho_'+q,gh((ub[1][0],ub[1][1]*s,ub[1][2])),(0,0,1),(1,0,0),(.07*KX*max(1,UL),.05*KX,.04*KX))
    strefa('grzbiet',(-bl*.08,0,hw+.01),(1,0,0),(0,1,0),(bl*.46,cw*.55,cd*.5)); strefa('klatka',(bl*.62,0,hw-cd*.9),(0,0,1),(0,1,0),(cd*.95,cw*.8,bl*.18)); strefa('kark',S0*.5+H0*.5+a3(-.02,0,.03),H0-S0,(0,1,0),(nl*.6,cw*.8,cw*.7)); strefa('czolo',gh((.17,0,.855)),(1,0,0),(0,1,0),(.08*KX,.07*KX,.05*KX))
    if D.get('ogon')!='brak': strefa('ogon',(TA[1]+TA[2])/2 if hasattr(TA[1],'shape') else TA[1],np.array(TA[3])-np.array(TA[0]),(0,1,0),(ol*.62,cw*.7,cw*.7))
SP['strefy']=ST; SP['punkty']=dict(uszy=[t_(gh((ub[0][0]*.5+ub[1][0]*.5,(ub[0][1]+ub[1][1])/2*s,(ub[0][2]+ub[1][2])/2-.02))) for s in(1,-1)],pazury=[[b_,x_,y_] for b_,x_,y_ in PZ],nos=t_(gh((NX,0,NZ))),glowa=t_(gh((.18,0,.80))),srodek=t_(np.array(P0).mean(0)))
kol_=kolej.kolej(np.clip(AO4,0,1),L); [BIN.__setitem__(slice(SP['wlosy'][k][0],SP['wlosy'][k][0]+SP['wlosy'][k][1]*np.dtype(SP['wlosy'][k][2]).itemsize),np.frombuffer(BIN,SP['wlosy'][k][2],SP['wlosy'][k][1],SP['wlosy'][k][0]).reshape(NW,-1)[kol_].tobytes()) for k in('pk','ls','ao4','p','nr','d','L','k','s','bi','bw')]; SP['wlosy']['kolej']=1; SP['parametry']={k:D[k] for k in D}; SP['parametry']['FS']=FS; SP['parametry']['pow_kat']=1.42; SP['bin']=len(BIN); SP['skora_l']=1; open(OUT+'pies_%s.bin'%ID,'wb').write(BIN); json.dump(SP,open(OUT+'pies_%s.json'%ID,'w')); print('ZAPIS',len(BIN)/1e6)
if 'podglad' in A:
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    kol=dict(wasy=(.9,.9,.9),skora=(.7,.5,.35),oko=(.02,.01,.01),nos_k=(.02,.02,.02),nos=(.02,.02,.02),jezyk=(.7,.25,.28),pazur=(.1,.1,.1),obroza=(.05,.08,.2),powieka=(.02,.02,.02))
    for d in SP['siatki']:
        if d['m']=='strefa': continue
        p=np.frombuffer(BIN,np.float32,d['p'][1],d['p'][0]).reshape(-1,3); f=np.frombuffer(BIN,np.uint32,d['i'][1],d['i'][0]).reshape(-1,3); me=bpy.data.meshes.new(d['n']); me.from_pydata(p.tolist(),[],f.tolist()); me.shade_smooth(); o=bpy.data.objects.new(d['n'],me); bpy.context.collection.objects.link(o); mm=bpy.data.materials.get(d['m']) or bpy.data.materials.new(d['m']); mm.use_nodes=True; mm.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(*kol[d['m']],1); me.materials.append(mm)
    sc=bpy.context.scene; sc.render.engine='BLENDER_EEVEE'; w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.5,.55,1); sc.world=w; l=bpy.data.lights.new('s','SUN'); l.energy=3; lo_=bpy.data.objects.new('s',l); lo_.rotation_euler=(.7,.5,.3); sc.collection.objects.link(lo_)
    c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co; sc.render.resolution_x=600; sc.render.resolution_y=700
    rz=(hi-lo).max(); sr=(hi+lo)/2; gg_=gh((.2,0,.79))
    for i,(p,t,le) in enumerate(((sr+a3(1.3,1.25,.55)*rz,sr,44),(sr+a3(.02,2.,.1)*rz,sr,52),(gg_+a3(.75,.36,.12)*KX,gg_,75))):
        co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.lens=le; sc.render.filepath=KAT+'/../pod/bl_%s%d.png'%(ID,i); bpy.ops.render.render(write_still=True)
