"""Pierscien z drutu fi 2: ta sama metoda co sk.py (te same losowania), inne gardlo szczeliny.
Gardlo przy okraglym drucie: e(x)=e0+x^2/(2r), dlugosc zastepcza L=3pi/8*sqrt(2*r*e0); slup cieczy H nad gardlem 0,3-1,3 mm.
Zawijanie pod spod 0-40% (pasek 0-30%), wysuniecie 2 mm, przeciecie ok. 1,8 mm (dlugosc drutu 182)."""
import numpy as np, math, k63a as m, zbieranie as zz, sk
def przeciek(w,emax,H,bok,r=1.):
    G=w*zz.Q/(math.pi*zz.D); t=np.linspace(0,2*np.pi,721)[:-1]; e=np.maximum(emax/2*(1+np.cos(t)),1e-4)
    L=3*np.pi/8*np.sqrt(2*r*e); q=9.81*(1+H/L)*(e*1e-3)**3/(12*zz.NU)
    return (1-bok)*np.minimum(1,q/G).mean()+bok*min(1.,q.mean()/G)
def eta(a):
    q,w,z,u,h,bok,Dc=a; HE=2*round(q['HETP']/2); o=[]; roz=zz._roz
    zz._roz=lambda n: roz(n,wys=2.)
    for e in sk.E:
        c=(1-przeciek(w,e,h+.3,bok))*(1-1.8/(math.pi*58.5))*(1-u*4/3); o.append((c,float(zz.rownowazna(c,w,z,HETP=float(HE),Dc=Dc,n=12)[0])))
    zz._roz=roz; return o
if __name__=='__main__':
    import multiprocessing as mp, mc63
    n=300; q=mc63.losuj(n,7); g=np.random.default_rng(8); w=g.uniform(.10,.45,n); z=np.exp(g.uniform(np.log(50),np.log(300),n))
    g2=np.random.default_rng(9); u=g2.uniform(0,.3,n); h=g2.uniform(0,1,n); bok=g2.uniform(0,1,n); Dc=np.exp(g2.uniform(np.log(.8),np.log(2.7),n)); Q=[{k:v[i] for k,v in q.items()} for i in range(n)]
    with mp.get_context('spawn').Pool() as p:
        for nm,f in (('drut',eta),('pasek (kontrola)',sk.eta)):
            ET=np.array(p.map(f,[(Q[i],w[i],z[i],u[i],h[i],bok[i],Dc[i]) for i in range(n)],chunksize=5))
            for j,e in enumerate(sk.E):
                X=np.array(p.map(sk.got,[(Q[i],w[i],z[i],ET[i,j,1],150.) for i in range(n)],chunksize=5)) if nm=='drut' else None
                print(nm,e,'mm; skutecznosc 5/50/95%:',np.round(np.percentile(ET[:,j,1],[5,50,95]),2),'zebrane',np.round(np.median(ET[:,j,0]),2),'; ponad 5 mg/l: %d'%(X[:,1]>5).sum() if X is not None else '',flush=True)
