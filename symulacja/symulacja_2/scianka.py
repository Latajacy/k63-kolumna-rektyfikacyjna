
import os
import numpy as np, k63_model as m, mc63
m.TAB=m.tablice(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tab.npz'))
UK=['brak','gora','R49',300,150]
def lim(**k): return mc63.stop(m.symuluj(tryb=2,TBk=999,koniec=.95,**k))[0]
def siatka(a):
    H,w,z,u=a; k=dict(HETP=H,scianka=w,droga=z,stozki=u)
    r=m.symuluj(**k)
    return [r['serce'][-1],r['fuz'][-1],r['moc'][-1]]+[lim(D0=D,**k) for D in (15,20,25,30)]
def mc(a):
    q,w,z=a; q=dict(q); f=q.pop('fuz'); dTB=q.pop('dTB'); q['nbuf']=int(q['nbuf']); dom=dict(propanol=500*f,izobutanol=1000*f,izoamylowy=3000*f)
    o=[]
    for ww,u in ((0.,'R49'),(w,'brak'),(w,'gora'),(w,'R49'),(w,300)):
        k=dict(q,scianka=ww,droga=z,stozki=u,dom=dom); r=m.symuluj(TBk=84+dTB,**k)
        o.append([r['serce'][-1],r['fuz'][-1],r['moc'][-1],lim(**k)])
    return o
