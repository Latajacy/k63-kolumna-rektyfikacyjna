import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')          # bez tego procesy przeszkadzaja sobie nawzajem
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T, os.path.join(_T, '..', '2_gotowanie')]      # wspolny model gotowania
import numpy as np, zbieranie as zz, sk
from zab import LC
E=(.05,.10,.15)
_r=zz._roz
def powrot(q):   # q: 4 liczby losowe 0-1. pasek: ciecz mija styki ze sprezynkami na boku i na spodzie; zabki: ucieka przez dna wciec albo zawija na czubku
    s=3.8*(1+q[0]); a=LC*(.5+q[1]); return np.exp(-4*a/s), .08*q[2]+(1-.08*q[2])*.10*q[3]
def eta(a):
    q,w,z,h,bok,Dc,uu,war=a; H=2*round(q['HETP']/2); zz._roz=lambda n,_w=(1.5 if war=='pasek' else 2.25): _r(n,wys=_w); o=[]
    for e in E:
        c=zz.zebrane(w,e,uu,h,bok); o.append((c,float(zz.rownowazna(c,w,z,HETP=float(H),Dc=Dc,n=12)[0])))
    zz._roz=_r; return o
