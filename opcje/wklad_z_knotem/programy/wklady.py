# -*- coding: utf-8 -*-
"""Wkłady z siatki do rury 60 mm: kształt kanałów z tego, co da się wygiąć, i stos krążków przy 2,5 kW.
Rodzaje: 'plaster' (paski trapezowe grzbiet do grzbietu), 'pakiet' (proste paski, gładki i trapezowy na przemian), 'rulon_sinus' i 'rulon_trapez' (gładki pasek + pasek z falą)."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.ndimage import distance_transform_edt
from shapely.geometry import LineString,Point,box
from shapely.ops import unary_union
from shapely import contains_xy
TU=os.path.dirname(os.path.abspath(__file__)); RZ=29.95
S0=dict(us=.61,rv=1.472,muv=1.04e-5,Dv=1.6e-5,rL=750.,muL=.45e-3,Dl=3e-9,sg=.0175); G9=9.81     # szczyt kolumny przy 2500 W: para i ciecz ok. 96,5% obj., 78 st. C
def rulon(t,HF,LAM,trapez,kat=70):
    src=open(os.path.join(TU,'geometria.py'),encoding='utf-8').read().replace('np.arange(16,8,-.5)','np.arange(26,4,-.5)').replace('np.sin(DP*S/LAM)','FALA(DP*S/LAM)')
    src=src.replace('T,HF,LAM,H=0.30,2.0,4.0,50.0','T,HF,LAM,H=%g,%g,%g,50.0'%(t,HF,LAM))
    a=np.tan(np.radians(kat))*LAM/(2*(HF-t)); ns=dict(FALA=(lambda q:np.clip(a*2/np.pi*np.arcsin(np.sin(q)),-1,1)) if trapez else np.sin); exec(src,ns)
    (S,x),(Sf,f)=ns['paski'](); return [x[::2],f[::2]],dict(zwoje=ns['K']/2/np.pi,trzpien=2*ns['RK'],gladki=S[-1]/1e3,fala=float(np.hypot(*np.diff(f,axis=0).T).sum())/1e3)
def plaster(t,d):
    c=d/2; sk=c/np.tan(np.pi/3); f=((d+t)-.5*(c+t))/(np.sqrt(3)/2)-sk; L=2*(f+sk); R=RZ-t; P=[]; dl=0
    n=int(R//(c+t))+2
    for i in range(-n,n+1):
        y0=i*(c+t); k=np.arange(-20,21); px=[];py=[]
        for m in k:
            x0=m*L+(i%2)*L/2; px+=[x0-f/2,x0+f/2,x0+f/2+sk,x0+f/2+sk+f]; py+=[y0,y0,y0+c,y0+c]
        P.append(LineString(np.c_[px,py]))
    kolo=Point(0,0).buffer(R,128); dl=sum(p.intersection(kolo).length for p in P)/1e3
    return P,dict(plaska=f,skos=sk,fala=L,wys_fali=c+t,paski=sum(p.intersection(kolo).length>4 for p in P),dlugosc=dl)
def pakiet(t,HF,LAM,kat=70):      # proste paski na przemian: gładki, z falą, gładki ...; każdy docięty do cięciwy krążka
    a=np.tan(np.radians(kat))*LAM/(2*(HF-t)); R=RZ-t; kolo=Point(0,0).buffer(R,128); X=np.arange(-R,R,.05); n=int(R//(HF+t))+2; P=[]; g=f=0; r=np.random.default_rng(3)
    for i in range(-n,n+1):
        y0=(i+.5)*(HF+t); q=LineString([(-R,y0),(R,y0)]); w=LineString(np.c_[X,y0+(HF+t)/2+(HF-t)/2*np.clip(a*2/np.pi*np.arcsin(np.sin(2*np.pi*(X/LAM+r.random()))),-1,1)])
        P+=[q,w]; g+=q.intersection(kolo).length; f+=w.intersection(kolo).length
    return P,dict(gladki=g/1e3,fala=f/1e3,paski=sum(p.intersection(kolo).length>4 for p in P))
def ksztalt(rodzaj,t,r_nar=0.,**k):
    """wielokąty wolnych kanałów (mm) i opis; r_nar: promień łuku cieczy w narożnikach kanałów"""
    kr=Point(0,0).buffer(RZ,128)
    if rodzaj in('plaster','pakiet'):
        P,o=plaster(t,k['d']) if rodzaj=='plaster' else pakiet(t,k['HF'],k['LAM']); s=unary_union([p.buffer(t/2+.004,join_style=1,cap_style=2) for p in P]).union(kr.difference(Point(0,0).buffer(RZ-t,128)))
    else:
        P,o=rulon(t,k['HF'],k['LAM'],rodzaj=='rulon_trapez'); s=unary_union([LineString(p).buffer(t/2+.012,cap_style=2) for p in P])
    w=kr.difference(s); w=[g for g in getattr(w,'geoms',[w]) if g.area>.15 and 4*g.area/g.length>.6]      # węższe szpary wypełnia ciecz, para tamtędy nie idzie
    if r_nar>0: w=[g.buffer(-r_nar).buffer(r_nar) for g in w]; w=[max(getattr(g,'geoms',[g]),key=lambda q:q.area) for g in w if g.area>.1]
    return w,o
def kanal(g,N=44):
    """laminarna para w kanale o dowolnym kształcie: fRe (jak 16 dla koła) i Sh; siatka kwadratowa z poprawką odległości do ścianki"""
    A,P=g.area,g.length; dh=4*A/P; h=dh/N; x0,y0,x1,y1=g.bounds
    X,Y=np.meshgrid(np.arange(x0+h/2,x1,h),np.arange(y0+h/2,y1,h),indexing='ij'); M=np.zeros((X.shape[0]+2,X.shape[1]+2),bool); M[1:-1,1:-1]=contains_xy(g,X,Y)
    idx=-np.ones(M.shape,int); n=M.sum(); idx[M]=np.arange(n); i,j=np.where(M); r=[];c=[];d=np.zeros(n)
    for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
        q=idx[i+a,j+b]; m=q>=0; r.append(np.where(m)[0]); c.append(q[m]); d+=np.where(m,1,2.)       # ścianka średnio pół oczka za ostatnim punktem
    r=np.concatenate(r+[np.arange(n)]); c_=np.concatenate(c+[np.arange(n)]); v=np.concatenate([np.ones(len(r)-n),-d])/h**2
    lu=sl.splu(sp.csc_matrix((v,(r,c_)),shape=(n,n))); u=lu.solve(-np.ones(n)); um=u.mean(); th=lu.solve(-u/um); tb=(u*th).mean()/um
    return dh**2/(2*um), A/P*dh/tb                                      # fRe=dh^2/(2 um), Sh=(A/P)*dh/theta_m
def przygotuj(rodzaj,t,px=.1,**k):
    w,o=ksztalt(rodzaj,t,**k); A=np.array([g.area for g in w]); P=np.array([g.length for g in w]); fs=np.array([kanal(g,26) for g in w])
    from PIL import Image,ImageDraw
    n=int(60/px); im=Image.new('I',(n,n),0); dr=ImageDraw.Draw(im)
    for i,g in enumerate(w):
        dr.polygon([((x+30)/px-.5,(y+30)/px-.5) for x,y in g.exterior.coords],fill=i+1)
    lab=np.array(im); ij=distance_transform_edt(lab==0,return_distances=False,return_indices=True); nb=lab[ij[0],ij[1]]
    kr=np.pi*30**2; wm=1-A.sum()/(np.pi*RZ**2)
    return dict(A=A,P=P,fRe=fs[:,0],Sh=fs[:,1],lab=nb-1,siatka=lab==0,px=px,opis=o,udz=wm,l=(np.pi*RZ**2-A.sum())/P.sum(),dh=4*A/P,a=P.sum()/kr*1e3)
def knot(D,dw=.15,eps=.634,mn=1.,s=S0):
    q=s['us']*s['rv']/s['rL']; w=D['udz']; ul=q/w/eps; Pe=ul*dw*1e-3/s['Dl']; DT=s['Dl']*(.5+.025*Pe**1.1*mn); K=eps**3*(dw*1e-3)**2/(122*(1-eps)**2)
    z=K*w*s['rL']*G9/s['muL']/q; return dict(kL=3*DT/(D['l']*1e-3),zapas=z,Pmax=140+2360*z)
def stos(D,kLs,H=1.34,l=.05,s=S0,sig=.03,sig_c=.02,sig_L=.1,szcz=0.,rura='brak',dziury=0.,pts=30000,seed=0,slepe_obw=False):
    """rura: 'brak' | 'stara' (sucha szczelina z parą, ciecz proporcjonalnie do obwodu) | 'pelna' (szczelina pełna cieczy, przepływ ~ szcz^3)"""
    r=np.random.default_rng(seed); K=round(H/l); Dk=.06; R=Dk/2; F=np.pi*R*R; dA=F/pts; Q=s['us']*F; G=s['us']*s['rv']
    j=np.arange(pts)+.5; q=np.sqrt(j/pts)*R; f=(j*2.399963229728653)%(2*np.pi); X,Y=q*np.cos(f),q*np.sin(f); n0=len(D['A']); N=D['lab'].shape[0]; dyski=[]; sty=[]
    for k in range(K):
        th=r.random()*2*np.pi; xr=X*np.cos(th)-Y*np.sin(th); yr=(X*np.sin(th)+Y*np.cos(th))*(-1)**k
        ix=np.clip(((xr*1e3+30)/D['px']).astype(int),0,N-1); iy=np.clip(((yr*1e3+30)/D['px']).astype(int),0,N-1)
        kod=D['lab'][iy,ix]; sty.append(D['siatka'][iy,ix]); ng=36 if rura!='brak' else 0
        if ng: kod=np.where(q>R*(1-2*.012),n0+np.floor(f/(2*np.pi)*36).astype(int),kod)      # pas przy rurze: tylko do rozdziału strug
        u,inv,cnt=np.unique(kod,return_inverse=True,return_counts=True); n=len(u); g=u>=n0; uu=np.where(g,0,u)
        cx=np.bincount(inv,X)/cnt; cy=np.bincount(inv,Y)/cnt; pole=np.zeros(n)
        for _ in range(6): kx,ky=r.normal(0,1/.008,2); pole+=np.cos(kx*cx+ky*cy+r.random()*6.28)
        di=D['dh'][uu]*1e-3*np.exp(sig*r.normal(size=n)+pole*sig_c/np.sqrt(3)); Ak=D['A'][uu]*1e-6; per=D['P'][uu]*1e-6*1e3; Sh=D['Sh'][uu].copy(); fR=D['fRe'][uu].copy()
        if ng: di=np.where(g,2*szcz,di); Ak=np.where(g,2*np.pi*R*szcz/36,Ak); per=np.where(g,2*np.pi*R*2/36,per); Sh=np.where(g,8.235,Sh); fR=np.where(g,24,fR)
        V=di**2/fR*Ak
        if rura=='pelna': V=np.where(g,V*1e-6,V)
        if dziury>0: V=np.where((r.random(n)<dziury)&~g,V*1e-3,V)
        V/=V.sum(); L=per*np.exp(sig_L*r.normal(size=n)-sig_L**2/2); fi=0
        if rura=='pelna':
            fi=min(.9,szcz**3*s['rL']*G9/(12*s['muL'])*2*np.pi*R/(G*F/s['rL'])); L=np.where(g,0,L); L=L/L.sum()*(1-fi)+np.where(g,fi/36,0)
        L/=L.sum(); uk=V*Q/Ak; Gz=uk*di**2/(s['Dv']*l); She=Sh+.0668*Gz/(1+.04*Gz**(2/3)); HG=uk*di**2/(4*She*s['Dv'])
        lam=V/L; HL=(L*G*F/s['rL'])/(kLs*per); Nt=l/(HG+lam*HL); e=1-lam; e=np.where(abs(e)<1e-6,1e-6,e); E=np.exp(np.clip(-Nt*e,-600,600)); eff=(1-E)/(1-lam*E)
        dyski.append((inv,n,cnt*dA,V,L,eff,lam,cx,cy))
    p=np.sqrt(F/n0)
    def mieszaj(d1,d2,f1,f2):
        i1,n1,A1,i2,n2,A2=d1[0],d1[1],d1[2],d2[0],d2[1],d2[2]; W=np.zeros((n1,n2)); np.add.at(W,(i1,i2),np.sqrt(f1[i1]/A1[i1]*f2[i2]/A2[i2])*dA)
        W+=.02*np.sqrt(f1[:,None]*f2[None,:])*np.exp(-np.hypot(d1[7][:,None]-d2[7][None,:],d1[8][:,None]-d2[8][None,:])/p); x=np.ones(n1)
        for it in range(4000):
            y=f2/(x@W); x=f1/(W@y)
            if it%20==19 and np.abs(y*(x@W)-f2).max()<1e-6*f2.mean(): break
        else: raise RuntimeError('rozdział strug nie zbiegł się')
        return x[:,None]*W*y[None,:]
    R_=np.zeros((dyski[-1][1],)*2); T_=[None]*K
    for k in range(K-2,-1,-1):
        e1,V1,L1=dyski[k][5],dyski[k][3],dyski[k][4]; V2,L2,e2,l2=dyski[k+1][3:7]; n2=dyski[k+1][1]
        My=mieszaj(dyski[k],dyski[k+1],V1,V2).T/V2[:,None]; Mx=mieszaj(dyski[k],dyski[k+1],L1,L2)/L1[:,None]
        C=(1-l2*e2)[:,None]*R_; C[np.arange(n2),np.arange(n2)]+=l2*e2; Pm=Mx@C; T=np.linalg.solve(np.eye(n2)-(My*e1)@Pm,My*(1-e1)); T_[k]=T; R_=Pm@T
    y=np.ones(dyski[0][1]); x0=R_@y; b=dyski[0]; X0=(b[4]*(x0+b[6]*b[5]*(y-x0))).sum()
    for k in range(K-1): y=T_[k]@y
    n,A,V,L,e,la=dyski[-1][1:7]; Yt=(V*(y-e*y)).sum(); bil=abs((1-X0)-Yt)/max(Yt,1e-12)
    return dict(HETP=1e3*K*l*Yt/(1-Yt),bilans=float(bil),rura_ciecz=float(fi),styk=float(np.mean([(a&b_).mean()/a.mean() for a,b_ in zip(sty,sty[1:])])))
def _J(a): return stos(*a[0],**a[1])
def licz(z,w=4):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(w) as ex: return list(ex.map(_J,z))
def _P(a): return przygotuj(a[0],a[1],**a[2])
def przygotuj_wiele(z,w=4):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(w) as ex: return list(ex.map(_P,z))
