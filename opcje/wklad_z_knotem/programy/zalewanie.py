# -*- coding: utf-8 -*-
"""Zalewanie wkładu z siatki w rurze 60 mm (szczyt kolumny, pełny refluks). Uruchomienie: python zalewanie.py (kilka minut).
1. Ile cieczy przeniosłaby sama siatka wypełniona po brzegi (siatka.py).
2. Punkt pracy przy 2,5 kW: ciecz w siatce i w narożnikach kanałów (łuki o promieniu r=sigma/Pc), para środkiem, przepływ laminarny.
3. Próg zalania ze wzoru Wallisa, C=0,725 (ostre krawędzie). Wzór pochodzi z rur szerszych niż te kanały, więc to przybliżenie.
4. Złącza: przy jakim udziale stykającej się siatki ciecz przestaje się mieścić (zgrubny wzór na opór styku)."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','1'); TU=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,TU)
import json, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import brentq
import wklady as M
from siatka import kd_Pc
S=M.S0; g9=9.81; F=np.pi*.03**2; G25=S['us']*S['rv']*F; SIN=('rulon_sinus',dict(HF=2.,LAM=4.))      # G25: kg/s pary przy 2500 W na grzałce
PRZYPADKI={'rulon 2 x 4, siatka 0,20/0,15':(.15,.35,28)+SIN,'rulon 2 x 4, siatka 0,25/0,16':(.16,.41,31)+SIN,'rulon 2 x 4, siatka 0,25/0,20':(.20,.45,27)+SIN,'rulon 2 x 4, siatka 0,20/0,125':(.125,.325,26)+SIN,
 'rulon 2,3 x 4,6, siatka 0,20/0,15':(.15,.35,28,'rulon_sinus',dict(HF=2.3,LAM=4.6)),'pakiet pasków 2,3 x 4,6, siatka 0,20/0,15':(.15,.35,28,'pakiet',dict(HF=2.3,LAM=4.6)),'plaster miodu 2 mm, siatka 0,20/0,15':(.15,.35,28,'plaster',dict(d=2.))}
def dwie_fazy(g,r,N=64):
    """g wielokąt kanału (mm), r promień łuków (mm). Zwraca przepływy (m3/s na 1 Pa/m): ciecz i para od gradientu ciśnienia i od ciężaru cieczy, pole pary, obwód pary"""
    A,P=g.area,g.length; h=4*A/P/N; x0,y0,x1,y1=g.bounds; X,Y=np.meshgrid(np.arange(x0+h/2,x1,h),np.arange(y0+h/2,y1,h),indexing='ij')
    m=np.zeros((X.shape[0]+2,X.shape[1]+2),bool); m[1:-1,1:-1]=M.contains_xy(g,X,Y); o=g.buffer(-r,32).buffer(r,32)
    if o.is_empty: return None                      # łuki się zeszły: korek
    gaz=np.zeros_like(m); gaz[1:-1,1:-1]=M.contains_xy(o,X,Y); gaz&=m; n=m.sum(); idx=-np.ones(m.shape,int); idx[m]=np.arange(n); mu=np.where(gaz,S['muv'],S['muL'])[m]; i,j=np.where(m); R=[];K=[];V=[];D=np.zeros(n)
    for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
        q=idx[i+a,j+b]; w=q>=0; mf=2*mu[w]*mu[q[w]]/(mu[w]+mu[q[w]]); R.append(np.where(w)[0]); K.append(q[w]); V.append(mf); D[w]+=mf; D[~w]+=2*mu[~w]
    A_=sp.csc_matrix((np.r_[tuple(V)+(-D,)],(np.r_[tuple(R)+(np.arange(n),)],np.r_[tuple(K)+(np.arange(n),)])),shape=(n,n))/(h*1e-3)**2
    lu=sl.splu(A_); L=~gaz[m]; w1=lu.solve(-np.ones(n)); w2=lu.solve(-L.astype(float)); da=(h*1e-3)**2
    return w1[L].sum()*da,w1[~L].sum()*da,w2[L].sum()*da,w2[~L].sum()*da,(~L).sum()*h*h
def _f(a): return dwie_fazy(*a)
def dlugosc(o): return o['dlugosc'] if 'dlugosc' in o else o['gladki']+o['fala']
def wallis(dh,wolne,film,C=.725):
    q=(g9*S['rL']*dh*1e-3)**.5; m=lambda P:(P-140)/2360*G25/(F*wolne)
    return brentq(lambda P:(m(P)/S['rv']**.5/q)**.5+((m(P)/S['rL']**.5/q)**.5 if film else 0)-C,141,1e5)
def zlacze(c,dl,kd,t): return S['muL']*G25/S['rL']/dl*t*1.17e-3/c*2/np.pi*np.log(1/np.sin(np.pi*c/2))/kd
PC=[30,40,50,60,75,85,100,115,130]
def _hetp(a): return M.stos(*a[0],**a[1])['HETP']
def _przyg(a): return M.przygotuj(a[0],a[1],**a[2])
def main():
    out={}
    with ProcessPoolExecutor(os.cpu_count() or 4) as ex:
        ss=sorted({v[:3] for v in PRZYPADKI.values()}); R=iter(list(ex.map(kd_Pc,[(d,p,n,q,S['sg']) for d,p,n in ss for q in [0]+PC]))); KD={x:[next(R)['kd'] for _ in range(len(PC)+1)] for x in ss}; pol=[]
        for nz,(d,p,n,ro,kw) in PRZYPADKI.items():
            kd=KD[(d,p,n)]; w,o=M.ksztalt(ro,2*d,**kw); A=np.array([g.area for g in w]); O=np.array([g.length for g in w]); dl=dlugosc(o); pr=np.argsort(A)[10::20]; wg=np.full(len(pr),A.sum()/A[pr].sum()); rg=S['rL']*g9
            T=np.array([x or (0,)*5 for x in ex.map(_f,[(w[j],S['sg']/q*1e3) for j in pr for q in PC])]).reshape(len(pr),len(PC),5); moc=[];us=[]
            for a in range(len(PC)):
                s=(T[:,a]*wg[:,None]).sum(0); ks=kd[a+1]*dl/S['muL']; Gp=(S['rL']*(s[2]+ks)*rg+S['rv']*s[3]*rg)/(S['rL']*(s[0]+ks)+S['rv']*s[1]); mv=S['rv']*(s[1]*Gp-s[3]*rg); moc.append(140+2360*mv/G25); us.append(S['rL']*ks*(rg-Gp)/mv)
            m=[-x for x in moc]; Pc=float(np.interp(-2500,m,PC)); r=S['sg']/Pc*1e3; dh=float((4*A/O*A).sum()/A.sum()); wo=float(A.sum()/(np.pi*900)); eps=1-np.pi*d*np.hypot(p,d)/(4*p*p); k50=kd[1+PC.index(50)]
            out[nz]=dict(prog_ostrozny_W=round(wallis(dh,wo,True)),prog_ciecz_w_siatce_i_naroznikach_W=round(wallis(dh,wo,False)),sama_pelna_siatka_W=round(140+2360*float(kd[0])*dl*S['rL']*rg/S['muL']/G25),podcisnienie_2500W_Pa=round(Pc),luk_w_naroznikach_mm=round(r,3),udzial_cieczy_w_siatce=round(float(np.interp(-2500,m,us)),2),
                srednica_hydrauliczna_mm=round(dh,2),wolny_przekroj=round(wo,2),najmniejszy_styk=round(brentq(lambda c:zlacze(c,dl,k50,2*d)-(Pc-30),.003,.9),3),moc_przy_podcisnieniu={str(a):round(float(b)) for a,b in zip(PC,moc)}); pol.append((ro,2*d,dict(kw,r_nar=r),eps,d))
        D=list(ex.map(_przyg,[x[:3] for x in pol])); z=[]
        for x,y in zip(D,pol):
            for mn,u in ((1.,{}),(1.,dict(sig=.10,sig_c=.05,sig_L=.3)),(.1,{})): z.append(((x,M.knot(x,dw=y[4],eps=y[3],mn=mn)['kL']),u))
        H=list(ex.map(_hetp,z))
    for i,n in enumerate(out): out[n]['HETP_mm']=dict(zip(('staranny','średni','słabe mieszanie w siatce'),[round(float(v),1) for v in H[3*i:3*i+3]])); print(n,out[n],flush=True)
    json.dump(out,open(os.path.join(TU,'zalewanie.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False)
if __name__=='__main__': main()
