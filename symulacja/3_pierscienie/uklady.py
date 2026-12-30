"""Porownanie ukladow stozkow i pierscieni przy 2500 W (obrecz z zabkami, szczelina 0,10 mm): ryzyko fuzli, serce i czas.
python uklady.py [liczba wariantow]"""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')          # bez tego procesy przeszkadzaja sobie nawzajem
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T, os.path.join(_T, '..', '2_gotowanie')]      # wspolny model gotowania
import numpy as np, k63_model as m
m.TAB=m.tablice(os.path.join(os.path.dirname(os.path.abspath(m.__file__)),'tab.npz'))
ZL=(200,400,800,1000)
def ust(u,e):   # uklad -> (stozki, pierscienie)
    return {'3 stozki':('R49',None),'3 stozki + 5 pierscieni':('R49',{'Z12':{z:e for z in ZL},'Z4':{150:e}}),'2 stozki':('gora',None),'2 stozki + pierscien na zlaczu':('gora',{'Z12':{600:e}}),
     '2 stozki + zlacze + 1 w Z1':('gora',{'Z12':{600:e,900:e}}),'2 stozki + 5 w zlozu':('gora',{'Z12':{z:e for z in ZL},'Z4':{150:e}}),'2 stozki + 5 w zlozu + zlacze':('gora',{'Z12':{z:e for z in ZL+(600,)},'Z4':{150:e}})}[u]
def f(a):
    q,P,D,w,z,et,u=a; q=dict(q); fz=q.pop('fuz'); dTB=q.pop('dTB'); q['nbuf']=int(q['nbuf']); q['P']*=P/2000.; q['D0']*=D/20.; dom=dict(propanol=500*fz,izobutanol=1000*fz,izoamylowy=3000*fz); st,pi=ust(u,et)
    r=m.symuluj(scianka=w,droga=z,dom=dom,stozki=st,pierscienie=pi,TBk=84+dTB,czujnik='T10',dT=99.,**q)
    s=(r['faza']==2)&(r['serce']>.3); i0=np.where(s)[0][0]; j=np.where(s&(r['Tcz']>=r['Tcz'][i0]+1.))[0]; j=j[0] if len(j) else -1
    return r['serce'][-1],r['t'][-1],r['fuz'][-1],r['serce'][j],r['fuz'][j],r['t'][j]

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
        et=np.array(p.map(por.eta,[(Q[i],w[i],z[i],h[i],bok[i],Dc[i],u[i,1],'zabki') for i in range(n)],chunksize=5))[:,1,1]
        for P,D,us in ((2500,20,('3 stozki','3 stozki + 5 pierscieni','2 stozki','2 stozki + pierscien na zlaczu','2 stozki + zlacze + 1 w Z1','2 stozki + 5 w zlozu','2 stozki + 5 w zlozu + zlacze')),(2500,25,('3 stozki','2 stozki + pierscien na zlaczu','2 stozki + 5 w zlozu + zlacze'))):
            for x in us:
                Y=np.array(p.map(f,[(Q[i],P,D,w[i],z[i],et[i],x) for i in range(n)],chunksize=5))
                print(P,'W',D,'ml/min',x,'| TB84: ryzyko %.0f%%, serce %.2f l, %.1f h | TB84 albo T10: %.0f%%'%(100*(Y[:,2]>5).mean(),np.median(Y[:,0]),np.median(Y[:,1]),100*(Y[:,4]>5).mean()),flush=True)
