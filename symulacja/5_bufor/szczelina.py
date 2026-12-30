"""Podnoszenie cieczy para w szczelinie miedzy kominem a tuleja (pompa gazowa).
lev = poziom w buforze liczony od otworow do wylotu rurek [0..1]. Model dryfu (Zuber-Findlay), opor jak dla mieszaniny.
Qw - cieplo przez sciane komina (wiecej u dolu), Qd - cieplo dna, gdy pecherze spod kolnierza trafiaja do szczeliny."""
import numpy as np
g=9.81; rl,rv,ml,mv=749.,1.45,4.35e-4,1.05e-5; LAT=39000.; Vm=.0290
QW=np.linspace(0,900,31); QD=np.linspace(0,400,9); LV=np.linspace(0,1,41)
def lev(Qw,Qd,W,d,RK=.03805,H=.210,C0=1.2,Vd=.20,otw=8,do=.006,N=60):
    """Poziom potrzebny, by W [ml/min] przelewalo sie przez wylot; wektorowo po W."""
    W=np.asarray(W,float)[:,None]; A=np.pi*((RK+d)**2-RK**2); z=((np.arange(N)+.5)/N)[None]
    jl=W/6e7/A; jg=(Qw*(1-(1-z)**2)+Qd)/LAT*Vm/A; j=jl+jg; a=jg/(C0*j+Vd); r=(1-a)*rl+a*rv; mu=(1-a)*ml+a*mv
    Re=np.maximum(r*j*2*d/mu,1.); f=np.where(Re<2000,96/Re,np.maximum(.316*Re**-.25,.04)); dp=((r*g+f*r*j*j/(4*d))*H/N).sum(1)
    vo=W[:,0]/6e7/(otw*np.pi/4*do**2); return (dp+1.5*rl*vo*vo/2)/(rl*g*H)
def tabela(d,**k):
    """W [ml/min] podnoszone przy (Qw,Qd,poziom)."""
    Wg=np.r_[0,np.geomspace(2,1200,60)]; T=np.zeros((len(QW),len(QD),len(LV)))
    for i,a in enumerate(QW):
        for j,b in enumerate(QD):
            if a+b<=0: continue
            L=np.maximum.accumulate(lev(a,b,Wg,d,**k)); T[i,j]=np.where(LV<L[0],0,np.interp(LV,L,Wg))
    return T
def qsc(dT,c=1.,hi=4000.,sc=.0015):
    """Strumien ciepla [W/m2] przez sciane 304 do wrzacej cieczy, wrzenie wg Coopera dla etanolu (x0,85 za mieszanine), ponizej konwekcja 250 W/m2K."""
    dT=np.asarray(dT,float); q=np.maximum(dT,0)*250.
    for _ in range(60):
        hb=np.maximum(c*.85*3.6*np.maximum(q,1)**.67,250.); q=.5*q+.5*np.maximum(dT,0)/(1/hi+sc/16+1/hb)
    return q
DT=np.linspace(0,30,61)
if __name__=='__main__':
    print('strumien q [kW/m2] przy dT 3,5,8,12,16 K:',(qsc([3,5,8,12,16])/1e3).round(1),' U:',(qsc([3,5,8,12,16])/np.array([3,5,8,12,16])).round(0))
    for d in (.0012,.0015,.00195,.0025,.003):
        print('szczelina %.2f mm: poziom dla 60 i 150 ml/min'%(d*1e3),*['| %dW %.0f%% %.0f%%'%(Q,*100*lev(Q,0,[60,150],d)) for Q in (75,150,300,500)],'| dno 150W+sciana 150W %.0f%% %.0f%%'%tuple(100*lev(150,150,[60,150],d)))
