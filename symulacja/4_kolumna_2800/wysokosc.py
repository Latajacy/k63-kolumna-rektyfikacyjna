"""Wplyw wysokosci zloza na czas i przedgony, 2500 W. python wysokosc.py [liczba wariantow]"""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')          # bez tego procesy przeszkadzaja sobie nawzajem
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T] + [os.path.join(_T, '..', d) for d in ('2_gotowanie', '3_pierscienie')]
import numpy as np, k63_model as m
m.TAB=m.tablice(os.path.join(os.path.dirname(os.path.abspath(m.__file__)), 'tab.npz'))
def pier(et,z4): return (200,et,150.) if z4==300 else (200,et)
def nom(a):
    """najwieksze stale tempo, przy ktorym 6,8 l serca ma do 5 mg/l fuzli i cale czas >=95,5% w OLM"""
    z12,z4,HE,P,litry=a; b=dict(P=P,HETP=HE,phi=.175,strata=1.2,mieszK=.5,nbuf=2,Tspl=65.,TBk=999,tmax=30.,koniec=.97,tryb=1,czujnik='T10',dT=99.,z12=z12,z4=z4,stozki=600.,scianka=.275,droga=122.,pierscienie=pier(.48,z4),cel_ml=litry*1000)
    def ok(D):
        r=m.symuluj(D0=D,**b); s=(r['faza']==2)&(r['serce']>.3); return r['serce'][-1]>=litry-.2 and r['fuz'][-1]<=5 and r['xO'][s].min()>=m.abv_x(.955), r['t'][-1]
    lo,hi,t=8.,70.,np.nan
    if not ok(lo)[0]: return np.nan,np.nan
    for _ in range(8):
        c=(lo+hi)/2; g,tt=ok(c)
        if g: lo,t=c,tt
        else: hi=c
    return lo,t
def mc(a):
    q,z12,z4,w,z,et,P,kw=a; q=dict(q); fz=q.pop('fuz'); dTB=q.pop('dTB'); q['nbuf']=int(q['nbuf']); q['P']*=P/2000.; dom=dict(propanol=500*fz,izobutanol=1000*fz,izoamylowy=3000*fz)
    r=m.symuluj(scianka=w,droga=z,dom=dom,stozki=600.,pierscienie=pier(et,z4),TBk=84+dTB,**kw,czujnik='T10',dT=99.,z12=z12,z4=z4,**q)
    s=(r['faza']==2)&(r['serce']>.3); i0=np.where(s)[0][0]; f=lambda c:(lambda j: j[0] if len(j) else len(r['t'])-1)(np.where(s&c)[0])
    i=f(r['TB']>=84+dTB); j=min(i,f(r['Tcz']>=r['Tcz'][i0]+1.)); k=f((r['xO']<m.abv_x(.955))|(r['fuz']>5))
    return r['serce'][i],r['t'][i],r['fuz'][i],r['serce'][j],r['fuz'][j],r['serce'][k],r['t'][k],r['moc'][i],r['mg'][i][1],r['mg'][i][2],r['mg'][i][0]

def losowe(n):
    import mc63, por
    q=mc63.losuj(n,7); g=np.random.default_rng(8); w=g.uniform(.10,.45,n); z=np.exp(g.uniform(np.log(50),np.log(300),n))
    g2=np.random.default_rng(9); g2.uniform(0,.3,n); h=g2.uniform(0,1,n); bok=g2.uniform(0,1,n); Dc=np.exp(g2.uniform(np.log(.8),np.log(2.7),n)); U=np.random.default_rng(10).uniform(size=(n,4)); u=np.array([por.powrot(x) for x in U])
    return [{k:v[i] for k,v in q.items()} for i in range(n)],w,z,h,bok,Dc,u
if __name__=='__main__':
    import multiprocessing as mp, por
    n=int(sys.argv[1]) if len(sys.argv)>1 else 300
    Q,w,z,h,bok,Dc,u=losowe(n)
    with mp.get_context('spawn').Pool() as p:
        HH=[(600,300),(900,300),(1050,300),(1200,300),(1350,300),(1500,300),(1800,300),(2100,300),(1200,150),(1200,450),(1200,600)]
        N=p.map(nom,[(a,b,H,2500.,6.8) for a,b in HH for H in (30.,42.,55.)],chunksize=1)
        for i,(a,b) in enumerate(HH): print('pod OLM',a,'nad OLM',b,'czas 6,8 l [h] dla HETP 30/42/55:',[round(float(x[1]),1) for x in N[3*i:3*i+3]],flush=True)
        et=np.array(p.map(por.eta,[(Q[i],w[i],z[i],h[i],bok[i],Dc[i],u[i,0],'pasek') for i in range(n)],chunksize=5))[:,1,1]
        for a,b in HH:
            Y=np.array(p.map(mc,[(Q[i],a,b,w[i],z[i],et[i],2500,{}) for i in range(n)],chunksize=5)); print('pod',a,'nad',b,'ryzyko fuzli TB84 %.0f%%, serce %.2f l, aldehyd %.1f, octan %.1f mg/l'%(100*(Y[:,2]>5).mean(),np.median(Y[:,0]),np.median(Y[:,8]),np.median(Y[:,9])),flush=True)
