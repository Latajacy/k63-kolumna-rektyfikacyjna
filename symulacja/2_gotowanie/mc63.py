
import os
import numpy as np, k63_model as m
m.TAB=m.tablice(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tab.npz'))
def losuj(n,seed=63):
    g=np.random.default_rng(seed)
    return dict(HETP=np.clip(42*np.exp(.25*g.normal(size=n)),25,75), phi=g.uniform(.05,.30,n), zaw=g.uniform(.6,1.4,n), strata=1.2*np.exp(.35*g.normal(size=n)),
      P=2000*(1+.065*g.normal(size=n)), kf=np.exp(.15*g.normal(size=n)), mieszK=g.uniform(0,1,n), dalf=.08*g.normal(size=n), abv=g.uniform(.145,.17,n),
      fuz=np.exp(.45*g.normal(size=n)), Pzal=2750*np.exp(.13*g.normal(size=n)), Tspl=g.uniform(55,76,n), nbuf=g.integers(1,4,n), D0=20*(1+.07*g.normal(size=n)), dTB=.7*g.normal(size=n))
def stop(r,fmax=5.,xmin=.955):
    h=(r['faza']==2)&(r['serce']>.3); z=np.where(h&((r['xO']<m.abv_x(xmin))|(r['fuz']>fmax)))[0]
    i=z[0] if len(z) else len(r['t'])-1
    return r['serce'][i],r['t'][i],r['TB'][i]
def jeden(q):
    q=dict(q); f=q.pop('fuz'); dTB=q.pop('dTB'); q['nbuf']=int(q['nbuf']); dom=dict(propanol=500*f,izobutanol=1000*f,izoamylowy=3000*f)
    A=m.symuluj(dom=dom,TBk=84+dTB,**q)
    kon=A['odz'][-1]
    B=m.symuluj(dom=dom,bufor=0,koniec=kon,**q); C=m.symuluj(dom=dom,bufor=0,z12=1500.,koniec=kon,**q)
    o=[]
    for r in (A,B,C): o+=[r['serce'][-1],r['t'][-1],r['fuz'][-1],r['moc'][-1],r['obc'].max(),r['odz'][-1],r['mg'][-1][1],r['mg'][-1][2],r['mg'][-1][0],r['bilans']]
    for kw in ({},dict(bufor=0),dict(bufor=0,z12=1500.)):
        o+=list(stop(m.symuluj(dom=dom,tryb=2,TBk=999,koniec=.95,**{**q,**kw})))
    return o
