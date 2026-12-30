
import os
import numpy as np, k63_model as m, mc63
m.TAB=m.tablice(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tab.npz'))
VAR=[dict(stozki='R49'),dict(stozki='R49',pierscienie=(200,.5)),dict(stozki='R49',pierscienie=(200,.8)),dict(stozki='R49',pierscienie=(100,.5)),dict(stozki='R49',pierscienie=(100,.8)),dict(stozki='gora',pierscienie=(100,.5)),'male',"male+100"]
def f(a):
    q,w,z,v=a; q=dict(q); fz=q.pop('fuz'); dTB=q.pop('dTB'); q['nbuf']=int(q['nbuf']); dom=dict(propanol=500*fz,izobutanol=1000*fz,izoamylowy=3000*fz); u=VAR[v]
    if isinstance(u,str): q['HETP']*=.92; q['Pzal']*=.92; q['zaw']*=1.05; w*=.92; u=VAR[0] if u=='male' else VAR[3]
    k=dict(q,scianka=w,droga=z,dom=dom,**u); r=m.symuluj(TBk=84+dTB,**k)
    return [r['serce'][-1],r['fuz'][-1],mc63.stop(m.symuluj(tryb=2,TBk=999,koniec=.95,**k))[0],r['obc'].max()]
