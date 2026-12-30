"""Pierscien z drutu fi 2: ta sama metoda co sk.py , inne gardlo szczeliny.
Gardlo przy okraglym drucie: e(x)=e0+x^2/(2r), dlugosc zastepcza L=3pi/8*sqrt(2*r*e0); slup cieczy H nad gardlem 0,3-1,3 mm.
Powrot cieczy na scianke o 1/3 wiekszy niz przy pasku (u*4/3), wysuniecie 2 mm, przeciecie ok. 1,8 mm (dlugosc drutu 182)."""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')          # bez tego procesy przeszkadzaja sobie nawzajem
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T, os.path.join(_T, '..', '2_gotowanie')]      # wspolny model gotowania
import numpy as np, math, k63_model as m, zbieranie as zz, sk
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
