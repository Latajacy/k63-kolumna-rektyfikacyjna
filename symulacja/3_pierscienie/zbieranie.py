# -*- coding: utf-8 -*-
"""Ile cieczy ze scianki naprawde zbiera waski pierscien (pasek 3 x 1,5 mm).
1. szczelina: przeplyw laminarny grawitacyjny w wypelnionej szczelinie, q = g*e^3/(12*nu)*(1 + h/3mm); nie wiecej niz caly film
2. przeciecie pierscienia: przepuszcza swoja czesc obwodu
3. czesc zebranej cieczy zawija pod spod i wraca na scianke (u)
4. reszta trafia na sprezynki 1,5-5,3 mm od scianki, skad czesc szybko wraca; przeliczone modelem przekroju rury (promien.py)"""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')          # bez tego procesy przeszkadzaja sobie nawzajem
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T, os.path.join(_T, '..', '2_gotowanie')]      # wspolny model gotowania
import numpy as np, math, promien as pr
from scipy.optimize import brentq
NU=.435e-3/749.; Q=155./6e7; D=.0605
def przeciek(w, emax, h=0., bok=0., ksztalt='dotyka'):
    """emax: najwieksza szczelina [mm] (szczelinomierz); szczelina zmienia sie po obwodzie od 0 do emax. bok=1: ciecz splywa po pierscieniu do najszerszego miejsca"""
    G=w*Q/(math.pi*D); t=np.linspace(0,2*np.pi,721)[:-1]; e=emax/2*(1+np.cos(t)); q=9.81*(1+h/3.)*(e*1e-3)**3/(12*NU)
    lok=np.minimum(1,q/G).mean(); glob=min(1.,q.mean()/G); return (1-bok)*lok+bok*glob
def zebrane(w,emax,u=.15,h=.5,bok=.5,rozciecie=2.35):
    return (1-przeciek(w,emax,h,bok))*(1-rozciecie/(math.pi*59.))*(1-u)
def _roz(n,wys=1.5,dp=3.8):
    e=np.linspace(0,pr.R,n+1); a,b=pr.R-wys-dp,pr.R-wys; q=np.array([max(0,min(e[j+1],b)**2-max(e[j],a)**2) for j in range(n)]); return q/q.sum()
def rownowazna(c,w,z,HETP=40.,Dc=1.5,n=16,H=600.,zb=(200,400)):
    """skutecznosc, ktora w prostym modelu (oddanie rowno na cale zloze) daje te sama HETP"""
    k=dict(HETP=HETP,w=w,z=z,D=Dc,n=n,H=H,dz=10.); pr.kal(HETP,.8,H,10.)
    st=pr.rozklad_zew
    pr.rozklad_zew=_roz(n); a=pr.hetp(zb=[(q,c,'zew') for q in zb],**k)[0]
    e=np.linspace(0,pr.R,n+1); pr.rozklad_zew=(e[1:]**2-e[:-1]**2)/pr.R**2
    f=lambda x: pr.hetp(zb=[(q,x,'zew') for q in zb],**k)[0]-a
    x=0. if f(0.)<=0 else brentq(f,0,1,xtol=2e-3) if f(1.)<0 else 1.
    return x,a
