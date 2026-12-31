# Krążek z knotem zwijany z dwóch pasków siatki: wspólna geometria dla obrazków i dla FreeCAD (mm)
import numpy as np
T,HF,LAM,H=0.30,2.0,4.0,50.0      # grubość siatki, wysokość fali (z siatką), długość fali, wysokość krążka
RZ,NCIASNE=29.95,5                # promień zewnętrzny krążka, ciasne zwoje gładkiego paska tworzące trzpień
DP=2*np.pi
def h_fali(th,k):                 # wysokość fali: rośnie na pierwszym zwoju i maleje na ostatnim, dlatego rulon jest okrągły
    return HF*np.clip(np.minimum(th/DP,(k-th)/DP),0,1)
def promien(k,rk,n=720):          # promień środka gładkiego paska dla kątów od -NCIASNE obrotów do k+2pi
    d=DP/n; th=np.arange(-NCIASNE*n,int(round((k+DP)/d))+1)*d; r=np.empty(len(th))
    r[:n+1]=rk+T*(np.arange(n+1)/n); h=h_fali(th,k)
    for i in range(n+1,len(th)): r[i]=r[i-n]+T+h[i-n]
    return th,r
def dobierz():
    for zw in np.arange(16,8,-.5):
        k=zw*DP; rmax=promien(k,0.)[1].max()+T/2
        if .25<=RZ-rmax<2.5: return k,RZ-rmax
K,RK=dobierz()
def sciezka(th,r,ogon=0.,ds=.08):
    x=np.c_[r*np.cos(th),r*np.sin(th)]; tt=th
    if ogon>0:
        d=x[-1]-x[-20]; d/=np.hypot(*d); m=np.linspace(.2,ogon,int(ogon/.2)); x=np.r_[x,x[-1]+d*m[:,None]]; tt=np.r_[th,np.full(len(m),th[-1])]
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(x,axis=0).T))]; S=np.arange(0,s[-1],ds)
    x=np.c_[np.interp(S,s,x[:,0]),np.interp(S,s,x[:,1])]; t=np.gradient(x,axis=0); t/=np.hypot(*t.T)[:,None]
    return S,x,np.c_[t[:,1],-t[:,0]],np.interp(S,s,tt)
def paski(stop=None,ogon=0.,rozsun=None,k=None):
    """gładki i karbowany pasek (linie środkowe); stop = kąt, do którego już zwinięto"""
    k=K if k is None else k; th,r=promien(k,RK)
    if stop is not None: m=th<=stop; th,r=th[m],r[m]
    S,x,n,tt=sciezka(th,r,ogon); h=h_fali(tt,k if stop is None else 1e9); m=(h>=T)&(tt<=k)
    o=T/2+h/2+(h-T)/2*np.sin(DP*S/LAM)
    if rozsun is not None: o=o+rozsun(S)
    return (S,x),(S[m],(x+n*o[:,None])[m])
def brzegi(c,t=T):
    d=np.gradient(c,axis=0); d/=np.hypot(*d.T)[:,None]; n=np.c_[d[:,1],-d[:,0]]; return c+n*t/2,c-n*t/2
