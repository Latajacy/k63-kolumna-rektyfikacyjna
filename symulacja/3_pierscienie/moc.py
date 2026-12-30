"""Wyniki dla pracy na 2000 i 2500 W: serce, czas, ryzyko fuzli przy roznych sygnalach konca. Stad liczby ze str. 33 zeszytu."""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')          # bez tego procesy przeszkadzaja sobie nawzajem
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T, os.path.join(_T, '..', '2_gotowanie')]      # wspolny model gotowania
import numpy as np, k63_model as m
m.TAB=m.tablice(os.path.join(os.path.dirname(os.path.abspath(m.__file__)),'tab.npz'))
def f(a):
    q,P,D,w,z,et,sto,buf=a; q=dict(q); fz=q.pop('fuz'); dTB=q.pop('dTB'); q['nbuf']=int(q['nbuf']); q['P']*=P/2000.; q['D0']*=D/20.; dom=dict(propanol=500*fz,izobutanol=1000*fz,izoamylowy=3000*fz)
    k=dict(scianka=w,droga=z,dom=dom,stozki=sto,pierscienie=(200,et,150.) if et>0 else None,TBk=999,koniec=.95,czujnik='T10',dT=99.,**q)
    r=m.symuluj(**k); s=(r['faza']==2)&(r['serce']>.3); I=np.where(s)[0]; i0=I[0]
    def pierw(c): j=np.where(s&c)[0]; return j[0] if len(j) else len(r['t'])-1
    j=[pierw(r['TB']>=84+dTB),pierw(r['Tcz']>=r['Tcz'][i0]+1.),pierw(r['TB']>=85+dTB),pierw(r['TO']>=r['TO'][i0]+.15)]; j.append(min(j[0],j[1]))
    o=[]
    for i in j: o+=[r['serce'][i],r['t'][i],r['fuz'][i],r['moc'][i]]
    c=np.where(r['Lk']>1e-5)[0]; mid=I[len(I)//3]; x=r['xO'][mid]
    vml=m.vm(x)*6e4
    fb=np.nan
    if buf:
        b=m.symuluj(**{**k,'bufor':0}); jj=np.where(b['odz']>=r['odz'][j[0]])[0]; fb=b['fuz'][jj[0] if len(jj) else -1]
    return o+[60*r['t'][c[0]] if len(c) else np.nan, r['Vg'][mid]*vml-r['D'][mid], r['Vg'][mid]*39000., r['Vd'][mid]*39000., r['obc'].max()*q['Pzal'], fb]

if __name__=='__main__':                      # python moc.py [liczba wariantow]; 300 wariantow: kilka minut na 4 rdzeniach
    import multiprocessing as mp, mc63, por
    n=int(sys.argv[1]) if len(sys.argv)>1 else 300
    q=mc63.losuj(n,7); g=np.random.default_rng(8); w=g.uniform(.10,.45,n); z=np.exp(g.uniform(np.log(50),np.log(300),n))
    g2=np.random.default_rng(9); g2.uniform(0,.3,n); h=g2.uniform(0,1,n); bok=g2.uniform(0,1,n); Dc=np.exp(g2.uniform(np.log(.8),np.log(2.7),n)); U=np.random.default_rng(10).uniform(size=(n,4)); u=np.array([por.powrot(x) for x in U])
    Q=[{k:v[i] for k,v in q.items()} for i in range(n)]
    with mp.get_context('spawn').Pool() as p:
        et={'brak':np.zeros(n)}
        for j,war in enumerate(('pasek','zabki')): et[war]=np.array(p.map(por.eta,[(Q[i],w[i],z[i],h[i],bok[i],Dc[i],u[i,j],war) for i in range(n)],chunksize=5))[:,1,1]
        for P,D,war,sto,buf in ((2000,20,'brak','R49',0),(2000,20,'pasek','R49',0),(2500,20,'brak','brak',0),(2500,20,'brak','R49',0),(2500,20,'pasek','R49',1),(2500,20,'zabki','R49',0),(2500,25,'pasek','R49',0)):
            Y=np.array(p.map(f,[(Q[i],P,D,w[i],z[i],et[war][i],sto,buf) for i in range(n)],chunksize=5)); c=lambda j: np.nanpercentile(Y[:,j],[50,5,95]).round(1)
            print(P,'W',D,'ml/min, pierscienie:',war,', stozki:',sto,'| serce l',c(0),'czas h',c(1),'| ryzyko TB84, T10, TB85, TOLM, pierwszy [%]:',[int(round(100*(Y[:,4*r+2]>5).mean())) for r in range(5)],'| ciecz pod OLM',c(21),'| napelnianie min',c(20),flush=True)
