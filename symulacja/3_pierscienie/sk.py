"""Wspolne funkcje: skutecznosc paska i gotowanie z pierscieniami. Tabele licza tabela_szczeliny.py i licz.py."""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')          # bez tego procesy przeszkadzaja sobie nawzajem
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T, os.path.join(_T, '..', '2_gotowanie')]      # wspolny model gotowania
import numpy as np, k63_model as m, zbieranie as zz
m.TAB=m.tablice(os.path.join(os.path.dirname(os.path.abspath(m.__file__)),'tab.npz'))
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
