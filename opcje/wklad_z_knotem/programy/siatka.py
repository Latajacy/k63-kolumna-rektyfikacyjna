# -*- coding: utf-8 -*-
"""Ile cieczy przepuszcza jedna warstwa siatki tkanej: przepływ 3D między drutami (metoda siatkowa Boltzmanna), powierzchnia cieczy zależy od podciśnienia.
Sprawdzenie: siatka 100 oczek na cal, drut 0,114 mm, woda, 600 Pa: python siatka.py. Pomiar 8,1e-15 m3: Shattique i in. 2023, doi.org/10.1002/admi.202300326"""
import numpy as np
C=np.array([[0,0,0],[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1],[1,1,0],[-1,-1,0],[1,-1,0],[-1,1,0],[1,0,1],[-1,0,-1],[1,0,-1],[-1,0,1],[0,1,1],[0,-1,-1],[0,1,-1],[0,-1,1]])
W=np.array([1/3]+[1/18]*6+[1/36]*12); OP=[0,2,1,4,3,6,5,8,7,10,9,12,11,14,13,16,15,18,17]
def siatka(d,p,n,zc=1.0):
    """splot płócienny, komórka 2p x 2p, warstwa cieczy |z|<=zc*d; lustro w z = swobodna powierzchnia"""
    h=p/n; x=(np.arange(2*n)+.5)*h; nz=int(round(zc*d/h)); z=(np.arange(-nz,nz)+.5)*h; X,Y,Z=np.meshgrid(x,x,z,indexing='ij'); s=np.zeros(X.shape,bool)
    for k in (0,1):
        sg=(-1)**k
        zc1=sg*d/2*np.cos(np.pi*X/p); sl=1/np.sqrt(1+(d/2*np.pi/p*np.sin(np.pi*X/p))**2)
        for y0 in (k*p,k*p+2*p): s|=(Y-y0)**2+((Z-zc1)*sl)**2<(d/2)**2
        zc2=-sg*d/2*np.cos(np.pi*Y/p); sl=1/np.sqrt(1+(d/2*np.pi/p*np.sin(np.pi*Y/p))**2)
        for x0 in (k*p,k*p+2*p): s|=(X-x0)**2+((Z-zc2)*sl)**2<(d/2)**2
    return s,h
def druty_gora(d,p,n):
    """górny obrys drutów (mm) nad komórką 2p x 2p; -9 tam, gdzie prześwit"""
    m=4; s,h=siatka(d,p,n*m); nz=s.shape[2]; z=(np.arange(nz)-nz/2+1)*h; t=np.where(s.any(2),z[nz-1-np.argmax(s[:,:,::-1],2)],-9.)
    return t,h
def zamkniecie(t,h,R):
    """powierzchnia cieczy o krzywiźnie 2/R oparta na drutach: zamknięcie obrysu kulą o promieniu R"""
    N=t.shape[0]; m=min(int(R/h),int(.75*N)); q=np.arange(-m,m+1)*h; st=6 if m>60 else 3 if m>30 else 1
    a=np.arange(-(m//st)*st,m+1,st); K=[(i,j,(R*R-(i*i+j*j)*h*h)**.5) for i in a for j in a if (i*i+j*j)*h*h<R*R*.9999]
    c=np.full(t.shape,-99.)
    for i,j,b in K: np.maximum(c,np.roll(t,(i,j),(0,1))+b,out=c)
    e=np.full(t.shape,99.)
    for i,j,b in K: np.minimum(e,np.roll(c,(i,j),(0,1))-b,out=e)
    return e
def lbm2(sol,gaz,F=1e-6,nmax=6000,tol=1e-4):
    """przepływ wzdłuż x: na drutach brak poślizgu, na granicy z parą swobodny poślizg (odbicie lustrzane w z)"""
    fl=~(sol|gaz); om=1.; nu=1/6; L=3/16/.5+.5; omm=1/L; f=np.array([w*np.ones(sol.shape,np.float32) for w in W],np.float32); f[:,~fl]=0
    R=lambda a,c:np.roll(a,tuple(int(v) for v in c),(0,1,2)); LU=[int(np.where((C==c*np.array([1,1,-1])).all(1))[0][0]) for c in C]
    sb=[];gz=[];gb=[]
    for i in range(19):
        c=C[i]; zs=R(sol,c)&fl; zg=R(gaz,c)&fl; ok=zg&R(fl,(c[0],c[1],0))&(c[2]!=0); sb.append(zs|(zg&~ok)); gz.append(ok)
    old=0
    for it in range(nmax):
        rho=f.sum(0); u=[sum(C[i][a]*f[i] for i in range(19) if C[i][a])+(F/2 if a==0 else 0) for a in range(3)]; g=np.empty_like(f); g[0]=W[0]*rho
        for i in range(1,19,2):
            cu=3*(C[i][0]*u[0]+C[i][1]*u[1]+C[i][2]*u[2]); fm=(f[i]-f[i+1])/2; p=W[i]*rho; m=fm-omm*(fm-W[i]*cu)+W[i]*3*C[i][0]*F*(1-omm/2); g[i]=p+m; g[i+1]=p-m
        f[0]=g[0]
        for i in range(1,19):
            f[i]=R(g[i],C[i]); f[i][sb[i]]=g[OP[i]][sb[i]]
            if gz[i].any(): f[i][gz[i]]=R(g[LU[i]],(C[i][0],C[i][1],0))[gz[i]]
        f[:,~fl]=0
        if it%200==199:
            um=float((u[0]*fl).sum())/fl.size
            if abs(um-old)<tol*20*abs(um): break
            old=um
    return um*nu/F,it
def kd_Pc(a):
    """przewodność siatki kd (m3) przy podciśnieniu Pc (Pa); sg napięcie (N/m)"""
    d,p,n,Pc,sg=a; s,h=siatka(d,p,n); nz=s.shape[2]; z=(np.arange(nz)-nz/2+.5)*h
    if Pc>0:
        t,hh=druty_gora(d,p,n); e=zamkniecie(t,hh,2e3*sg/Pc); m=t.shape[0]//(2*n); e=e.reshape(2*n,m,2*n,m).mean((1,3))
    else: e=np.full(s.shape[:2],d)
    dol=-np.roll(e,n,0)                                  # spód to wierzch przesunięty o jeden drut
    g=((z[None,None]>e[...,None])|(z[None,None]<dol[...,None]))&~s; pad=np.ones(s.shape[:2]+(1,),bool)
    s2=np.concatenate([s,~pad],2); g2=np.concatenate([g,pad],2); k,it=lbm2(s2,g2)
    return dict(d=d,p=p,n=n,Pc=Pc,ciecz=float((~s&~g).sum()/s.size),grub=float((e-dol).min()),kd=k*h*h*s2.shape[2]*h*1e-9,it=it)
if __name__=='__main__':
    for n in (14,20,28): print(n,kd_Pc((.114,.254,n,600,.072)))
