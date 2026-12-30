"""Zloze w rurze 60,5 mm rozdzielone na pierscienie + film na sciance. Stan ustalony, liniowa rownowaga y=m*x.
Porownuje sposoby podania cieczy u gory i zbierania jej ze scianki. Zwraca zastepcza HETP."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
R=30.25; KOR={}; rozklad_zew=None
def kal(HETP,lam,H,dz):
    from scipy.optimize import brentq
    if (HETP,lam,H,dz) in KOR: return
    def f(c): KOR[(HETP,lam,H,dz)]=c; return hetp(HETP=HETP,lam=lam,H=H,dz=dz,w=0,wlot='rowno')[0]-HETP
    c=brentq(f,.8,2.5,xtol=1e-4); KOR[(HETP,lam,H,dz)]=c
def hetp(HETP=40., w=.30, D=1.5, z=100., Dv=.4, H=600., lam=.8, wlot='6 strug', zb=(), n=8, dz=5., kf=.05):
    """w: udzial cieczy na sciance w rownowadze; D: rozchodzenie cieczy na boki [mm]; z: droga wymiany ze scianka [mm]; Dv: mieszanie pary [mm]
    zb: lista (wysokosc od gory [mm], skutecznosc zbierania, promien oddania [mm]); kf: udzial wymiany masy, ktory zachowuje film"""
    e=np.linspace(0,R,n+1); A=np.pi*(e[1:]**2-e[:-1]**2); a=A/A.sum(); N=int(round(H/dz)); HTU=HETP*(lam-1)/np.log(lam) if lam!=1 else HETP
    # nowa HTU: HETP -> HTU_og dla lam
    def rozklad(r1,sr):
        rr=np.linspace(0,R,3001); g=np.exp(-((rr-r1)/sr)**2/2)*rr; q=np.array([g[(rr>=e[j])&(rr<=e[j+1])].sum() for j in range(n)]); return q/q.sum()
    W={'rowno':(a,0.),'sciana':(a*0,1.),'srodek':(rozklad(0,3.),0.),'6 strug':(rozklad(17,3.),0.)}
    l,f=W[wlot]; l=l*(1-f) if f<1 else l.copy()
    # przewodnosci boczne cieczy: strumien = D*2pi r/dr*(l/A roznica)*dz
    G=np.array([2*np.pi*e[j+1]/(e[1]) for j in range(n-1)]); m=n+1          # m: rdzen + film
    L=np.zeros((N+1,m)); L[0,:n]=l; L[0,n]=f; ex=1-np.exp(-dz/z)
    P=[]                                                                     # macierze przejscia cieczy (udzialy), osobno na krok
    B=np.zeros((n,n))
    for j in range(n-1):
        g=D*G[j]*dz; B[j,j]-=g/A[j]; B[j+1,j]+=g/A[j]; B[j+1,j+1]-=g/A[j+1]; B[j,j+1]+=g/A[j+1]
    from scipy.linalg import expm
    T0=np.eye(m); T0[:n,:n]=expm(B)                                          # T0[i,j]: ulamek cieczy j -> i
    # wymiana ze scianka: z zewn. pierscienia; w rownowadze film=w, pierscien ma (1-w)*a[-1]
    kout=(1-w)*ex; kin=min(w*ex/a[-1],.95) if w>0 else 0.; 
    S=np.eye(m); S[n,n-1]=kin; S[n-1,n-1]=1-kin; S[n-1,n]=kout; S[n,n]=1-kout
    if w==0: S=np.eye(m); S[n,n]=0; S[n-1,n]=1
    T=S@T0; zbk={int(round(q[0]/dz)):q for q in zb}
    Ts=[]
    for i in range(N):
        t=T
        if i in zbk:
            _,eta,r1=zbk[i]; C=np.eye(m); C[:n,n]=eta*(rozklad_zew if r1=='zew' else rozklad(r1,3.)); C[n,n]=1-eta; t=T@C
        Ts.append(t); L[i+1]=t@L[i]
    # uklad liniowy: xL[i+1,k] (po kroku), y[i,j] (para opuszcza krok i w gore), wlot x=0, wlot y=1; V=1, L=1/ (lam=mV/L => m=lam)
    nx=N*m; ny=N*n; I=[];J=[];V=[]; b=np.zeros(nx+ny); ix=lambda i,k:i*m+k; iy=lambda i,j:nx+i*n+j
    def add(r,c,v): I.append(r);J.append(c);V.append(v)
    Bv=np.zeros((n,n))
    for j in range(n-1):
        g=Dv*G[j]*dz; Bv[j,j]-=g/A[j]; Bv[j+1,j]+=g/A[j]; Bv[j+1,j+1]-=g/A[j+1]; Bv[j,j+1]+=g/A[j+1]
    Tv=expm(Bv); NT=dz/HTU*KOR.get((HETP,lam,H,dz),1.)
    for i in range(N):
        # para: y_i = Tv y_{i+1} - transfer/a ; transfer_j = NT*a_j*(ysr - m x_j)
        for j in range(n):
            q=NT*a[j]; r=iy(i,j); add(r,iy(i,j),a[j]+q)
            for s in range(n):
                if Tv[j,s]!=0:
                    if i<N-1: add(r,iy(i+1,s),-Tv[j,s]*a[s])
                    else: b[r]+=Tv[j,s]*a[s]
            add(r,ix(i,j),-q*lam*(1-0))
            # film dostaje niewielka wymiane z para zewnetrznego pierscienia
            if j==n-1: add(r,iy(i,j),NT*kf*w); add(r,ix(i,n),-NT*kf*w*lam)
        for k in range(m):
            r=ix(i,k); add(r,ix(i,k),max(L[i+1,k],1e-9))
            if i>0:
                for s in range(m):
                    if Ts[i][k,s]!=0: add(r,ix(i-1,s),-Ts[i][k,s]*L[i,s])
            if k<n: add(r,iy(i,k),-NT*a[k]); add(r,ix(i,k),NT*a[k]*lam)
            else: add(r,iy(i,n-1),-NT*kf*w); add(r,ix(i,n),NT*kf*w*lam)
    x=sl.spsolve(sp.csc_matrix((V,(I,J)),shape=(nx+ny,)*2),b)
    yt=(x[nx:nx+n]*a).sum(); xb=(x[(N-1)*m:N*m]*L[N]).sum()
    bil=1-yt-xb
    Ns=np.log((1-lam)/yt+lam)/np.log(1/lam) if lam!=1 else (1-yt)/yt      # Kremser, x0=0
    return H/Ns, L, bil
if __name__=='__main__':
    for dz in (5.,2.5): kal(40.,.8,600.,dz)
    print('w=0',[round(hetp(w=0,wlot='rowno',dz=d)[0],2) for d in (5.,2.5)])
    for q in ('rowno','6 strug','srodek','sciana'):
        o=hetp(wlot=q); print(q,round(o[0],1),'%.0e'%o[2],'film co 100 mm',np.round(o[1][::20,-1],2),'n14 %.1f dz2.5 %.1f'%(hetp(wlot=q,n=14)[0],hetp(wlot=q,dz=2.5)[0]))
    op={'nic':(), 'stozek w polowie':((300,.95,17),),'pierscien w polowie 60%':((300,.6,26),),'pierscien co 200, 50%':[(h,.5,26) for h in (200,400)],'pierscien co 200, 80%':[(h,.8,26) for h in (200,400)],
        'pierscien co 100, 50%':[(h,.5,26) for h in range(100,600,100)],'pierscien co 100, 80%':[(h,.8,26) for h in range(100,600,100)],'pierscien co 50, 50%':[(h,.5,26) for h in range(50,600,50)]}
    for w,z in ((.15,100),(.3,50),(.3,100),(.3,200),(.45,100)):
        print('w',w,'z',z,' wlot 6 strug:',' | '.join('%s %.1f'%(k,hetp(w=w,z=z,wlot='6 strug',zb=v)[0]) for k,v in op.items()),'| srodek %.1f sciana %.1f'%(hetp(w=w,z=z,wlot='srodek')[0],hetp(w=w,z=z,wlot='sciana')[0]))
    print('D,Dv',[(D,Dv,round(hetp(D=D,Dv=Dv)[0],1),round(hetp(D=D,Dv=Dv,wlot='srodek')[0],1),round(hetp(D=D,Dv=Dv,wlot='sciana')[0],1)) for D in (.8,1.5,2.7) for Dv in (.2,.8)])
    print('mniejsze sprezynki 3,5: HETP 37 w .28', end=' '); kal(37.,.8,600.,5.); print(round(hetp(HETP=37.,w=.276,z=100)[0],1))
