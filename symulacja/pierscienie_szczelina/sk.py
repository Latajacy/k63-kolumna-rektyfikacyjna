
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, k63a as m, zbieranie as zz
m.TAB=m.tablice(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tab.npz'))
E=(.05,.10,.15,.20,.30)
def eta(a):
    q,w,z,u,h,bok,Dc=a; H=2*round(q['HETP']/2)
    o=[]
    for e in E:
        c=zz.zebrane(w,e,u,h,bok); o.append((c,float(zz.rownowazna(c,w,z,HETP=float(H),Dc=Dc,n=12)[0])))
    return o
def got(a):
    q,w,z,et,poz=a; q=dict(q); fz=q.pop('fuz'); dTB=q.pop('dTB'); q['nbuf']=int(q['nbuf']); dom=dict(propanol=500*fz,izobutanol=1000*fz,izoamylowy=3000*fz)
    r=m.symuluj(TBk=84+dTB,scianka=w,droga=z,dom=dom,stozki='R49',pierscienie=(200,et,poz) if et>0 else None,**q); return r['serce'][-1],r['fuz'][-1]

if __name__=='__main__':                       # python sk.py : tabela z pliku SKUTECZNOSC.md, ok. 4 minut na 4 rdzeniach
    import multiprocessing as mp, mc63
    n=300; q=mc63.losuj(n,7); g=np.random.default_rng(8); w=g.uniform(.10,.45,n); z=np.exp(g.uniform(np.log(50),np.log(300),n))
    g2=np.random.default_rng(9); u=g2.uniform(0,.3,n); h=g2.uniform(0,1,n); bok=g2.uniform(0,1,n); Dc=np.exp(g2.uniform(np.log(.8),np.log(2.7),n)); Q=[{k:v[i] for k,v in q.items()} for i in range(n)]
    with mp.get_context('spawn').Pool() as p:
        ET=np.array(p.map(eta,[(Q[i],w[i],z[i],u[i],h[i],bok[i],Dc[i]) for i in range(n)],chunksize=5))
        for j,e in enumerate(E):
            X=np.array(p.map(got,[(Q[i],w[i],z[i],ET[i,j,1],150.) for i in range(n)],chunksize=5))
            print('najwieksza szczelina',e,'mm; skutecznosc 5/50/95%:',np.round(np.percentile(ET[:,j,1],[5,50,95]),2),'; ponad 5 mg/l: %d z 300'%(X[:,1]>5).sum(),flush=True)
