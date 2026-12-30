
import numpy as np, math
from numba import njit
from k63_model import tab
@njit(cache=False)
def sektory(K0, fr, VL, yb, HTU, zL, zV, Dz, H, dz, n_it, zbier):
    """Stan ustalony zloza podzielonego na 3 sektory. fr: udzialy cieczy u gory. VL: V/L... zwraca sklad pary u gory (zmieszanej)."""
    n=int(H/dz); x=np.full((n,3),.8); y=np.full((n,3),.85); xt=.85
    V=1.; L=V-Dz; kV=dz/zV/3; 
    f=np.zeros((n+1,3)); f[0]=fr
    for i in range(n):
        f[i+1]=1/3.+(f[i]-1/3.)*math.exp(-dz/zL)
    for it in range(n_it):
        ch=0.
        for i in range(n-1,-1,-1):                 # para w gore
            yin=np.empty(3)
            for s in range(3): yin[s]=y[i+1,s] if i<n-1 else yb
            m=yin.mean()
            for s in range(3): yin[s]=yin[s]+3*kV*(m-yin[s])
            for s in range(3):
                xx=x[i,s]; ys=tab(K0,xx)*xx; e=1-math.exp(-dz/HTU)
                yn=yin[s]+e*(ys-yin[s]); ch=max(ch,abs(yn-y[i,s])); y[i,s]=yn
        xt=y[0].mean()
        for i in range(n):                         # ciecz w dol; przeplyw miedzy sektorami wyrownuje udzialy
            for s in range(3):
                lin=L*f[i,s]; up=xt if i==0 else x[i-1,s]; num=lin*up; den=lin
                yin=y[i+1,s] if i<n-1 else yb
                if i<n-1: 
                    mm=y[i+1].mean(); yin=yin+3*kV*(mm-yin)
                num+=V/3*(yin-y[i,s])
                lo=L*f[i+1,s]
                # wymiana poprzeczna cieczy: ubywa w jednych sektorach, przybywa w innych
                if lo>lin:
                    sr=0.;su=0.
                    for q in range(3):
                        if f[i+1,q]<f[i,q]: sr+=(f[i,q]-f[i+1,q])*(xt if i==0 else x[i-1,q]); su+=f[i,q]-f[i+1,q]
                    num+=(lo-lin)*(sr/su if su>0 else up); den=lo
                    xn=num/den
                else: xn=(num-(lin-lo)*up)/lo
                x[i,s]=.5*x[i,s]+.5*min(max(xn,1e-4),.9999)
        if ch<1e-10 and it>50: break
    return xt,x,y,it
