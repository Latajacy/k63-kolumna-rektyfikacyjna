"""Sprawdzenie modelu pompy na opisanych probach z forum. Wymiary ich kominow zalozone."""
import os,sys
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
_T=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[_T,os.path.join(_T,'..','2_gotowanie')]
import numpy as np,k63p as m,szczelina as sz,multiprocessing as mp
m.TAB=m.tablice(os.path.join(_T,'..','2_gotowanie','tab.npz')); QT=sz.qsc(sz.DT)
B=dict(HETP=45.,nbuf=1,z12=900,TBk=999,koniec=.985,czujnik='T10',dT=99.,scianka=.2,stozki='gora',kom=250.,bufor=3.0,dt=5.)
PR={'proba A, 1 kW 16 l 45%':dict(P=1000.,wsad=16.,abv=.45,D0=17.,V_prz=.2,t_prz=60.,straty=(40.,25.,15.),t_stab=60.),
    'proba B, 2,45 kW 40 l 40%':dict(P=2450.,wsad=40.,abv=.40,D0=29.,V_prz=1.3,t_prz=360.,straty=(120.,25.,20.),t_stab=60.),
    'proba C, 2,3 kW nastaw 30 l 9,75%':dict(P=2300.,wsad=30.,abv=.0975,D0=28.,V_prz=.2,t_prz=60.,straty=(300.,35.,30.),t_stab=40.)}
OB={'proba A, 1 kW 16 l 45%':[(94.5,2.7,79.5),(99.2,1.4,82.),(99.8,1.0,83.8)],'proba B, 2,45 kW 40 l 40%':[(90.1,None,79.),(93.,None,79.6),(95.3,None,79.9),(97.5,None,80.8),(99.2,None,82.),(99.8,.66,96.)],
    'proba C, 2,3 kW nastaw 30 l 9,75%':[(97.,None,None),(99.,None,None),(99.8,.8,None)]}
def g(a):
    n,OD,c,d,Vd,C0,on=a; W=sz.tabela(d,RK=OD/2,H=.245,C0=C0,Vd=Vd)
    r=m.symuluj(pompa=(on,np.pi*OD*.025,0.,0,8.,c,0),WT=W,QT=QT,**PR[n],**B); s=r['faza']==2; o=[]
    for T0,l,tb in OB[n]:
        i=np.where(r['T0']>=T0)[0]; i=i[0] if len(i) else len(r['T0'])-1; o.append('%.1f: %.1f l%s, TB %.1f%s'%(r['T0'][i],3*np.mean(r['lev'][max(i-5,0):i+1]),' (zm. %s)'%l if l else '',r['TB'][i],' (zm. %s)'%tb if tb else ''))
    k=np.where(r['rusz']>0)[0]
    return '%-34s kom %.0f c %.1f d %.1f Vd %.2f C0 %.1f pompa %d | T0 rozruchu %s | '%(n,OD*1e3,c,d*1e3,Vd,C0,on,'%.1f'%r['T0'][k[0]] if len(k) else '-')+'; '.join(o)+' | bil %.0e'%r['bilans']
if __name__=='__main__':
    L=[(n,.0635,c,.0015,Vd,C0,1) for n in PR for c,Vd,C0 in ((1,.2,1.2),(.5,.2,1.2),(2,.2,1.2),(1,.1,1.),(1,.35,1.3))]+[(n,.0635,1,.0015,.2,1.2,0) for n in PR]
    with mp.get_context('spawn').Pool(4) as p:
        for o in p.imap(g,L): print(o,flush=True)
