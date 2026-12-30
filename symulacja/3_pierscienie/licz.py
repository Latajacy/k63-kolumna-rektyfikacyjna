"""python licz.py [liczba wariantow]: geometria, przyleganie, zalewanie, powrot cieczy, skutecznosc i ryzyko fuzli. 300 wariantow: ok. 5 minut na 4 rdzeniach."""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')          # bez tego procesy przeszkadzaja sobie nawzajem
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T, os.path.join(_T, '..', '2_gotowanie')]      # wspolny model gotowania
import numpy as np, k63_model as m, mc63, sk, por
from zab import *
def f(a):
    q,P,w,z=a; q=dict(q); fz=q.pop('fuz'); dTB=q.pop('dTB'); q['nbuf']=int(q['nbuf']); q['P']=q['P']*P/2000.
    r=m.symuluj(TBk=84+dTB,scianka=w,droga=z,stozki='R49',**q); return r['obc'].max()*q['Pzal'],r['obc'].max()

if __name__=='__main__':
    import multiprocessing as mp
    from scipy.stats import norm
    n=int(sys.argv[1]) if len(sys.argv)>1 else 300
    G={k:geom(**v) for k,v in W.items()}
    for k,v in G.items(): print(k,{a:round(float(b),3) for a,b in v.items()})
    for b in (1.5,.5): print('grubosc',b,'najwieksza szczelina, owal 0 / 0,05 / 0,1 mm na promieniu:',[round(max(szczelina(61.5,b=b,owal=o,faza=x)[1].max() for x in np.linspace(0,np.pi/2,5)),3) for o in (0,.05,.1)])
    g=np.random.default_rng(8); w=g.uniform(.10,.45,n); z=np.exp(g.uniform(np.log(50),np.log(300),n))
    g2=np.random.default_rng(9); g2.uniform(0,.3,n); h=g2.uniform(0,1,n); bok=g2.uniform(0,1,n); Dc=np.exp(g2.uniform(np.log(.8),np.log(2.7),n))
    U=np.random.default_rng(10).uniform(size=(n,4)); up,uz=np.array([por.powrot(x) for x in U]).T
    los=lambda s: (lambda q: [{k:v[i] for k,v in q.items()} for i in range(n)])(mc63.losuj(n,s))
    with mp.get_context('spawn').Pool() as p:
        Q=los(63); base=np.array([limit([1.],[1-a]) for a in w])
        for P in (2000,2700):
            N=np.array(p.map(f,[(Q[i],P,w[i],z[i]) for i in range(n)],chunksize=5))[:,0]
            r=lambda F: round(100*norm.cdf(np.log(F*N/2750)/.13).mean(),1); print(P,'W, szansa zalania %: bez pierscieni',r(1.))
            for k,v in G.items(): print('   ',k,'samo zwezenie',r(1/v['phi']),'; z ciecza pod krawedzia',r(np.array([base[i]/limit(*strefy(v['phi'],v['czub'],w[i],.85)) for i in range(n)])))
        Q=los(7)
        for war,u in (('pasek',up),('zabki',uz)):
            print(war,'powrot 5/50/95%',np.percentile(u,[5,50,95]).round(2))
            ET=np.array(p.map(por.eta,[(Q[i],w[i],z[i],h[i],bok[i],Dc[i],u[i],war) for i in range(n)],chunksize=5))
            for j,e in enumerate(por.E):
                X=np.array(p.map(sk.got,[(Q[i],w[i],z[i],ET[i,j,1],150.) for i in range(n)],chunksize=5))
                print('    szczelina',e,'skutecznosc 5/50/95%',np.percentile(ET[:,j,1],[5,50,95]).round(2),'ponad 5 mg/l: %d z %d'%((X[:,1]>5).sum(),n),flush=True)
