import numpy as np
from scipy.optimize import brentq
g=9.81; rl,rv,mu,sig=749.,1.55,4.35e-4,.0178; r_=39000.; A=lambda d,e=0:np.pi/4*(d*d-e*e)
def stan(P,str_=350):
    n=(P-str_)/r_; return n*8.314*351.4/101325, n*.0424/rl    # para m3/s, ciecz m3/s (pelny powrot)
W=lambda v,l,D:np.sqrt(v*np.sqrt(rv/(g*D*(rl-rv))))+np.sqrt(l*np.sqrt(rl/(g*D*(rl-rv))))
def Qw(h,D=.006,Cd=.6):
    y=np.linspace(0,min(h,D),400); b=2*np.sqrt(np.maximum((D/2)**2-(y-D/2)**2,0)); return np.trapezoid(Cd*b*np.sqrt(2*g*(h-y)),y)
def miejsca(ki,da,RI,okno,DR):
    return (('rura 60,5',A(.0605),.0605),('komin',A(ki),ki),('okno pod daszkiem',np.pi*(ki+.001)*okno,2*okno),('obok daszka',A(RI,da),RI-da))
for nm,ki,da,RI,okno in (('63,5: komin 40x1, daszek 46',.038,.046,.0605,.012),('63,5: komin 42x1, daszek 47',.040,.047,.0605,.012),('104: dzisiejszy',.0605,.074,.100,.0125)):
    print('\n==',nm)
    for P,s in ((2500,350),(2700,350),(2700,0),(4500,350)):
        q,l=stan(P,s); o=['%s v %.2f W %.2f'%(n,q/a,W(q/a,l/a,D)) for n,a,D in miejsca(ki,da,RI,okno,0)]
        vk=q/A(ki); va=q/A(RI,da); dp=.5*rv*(1.5*vk**2+1.0*(q/(np.pi*(ki+.001)*okno))**2+1.0*va**2); h=brentq(lambda h:3*Qw(h)-l,1e-6,.05)
        # kropla ktora jeszcze spada w szczelinie
        f=lambda d:np.sqrt(4/3*g*d*rl/(rv*max(.44,24/(rv*va*d/1.1e-5)*(1+.15*(rv*va*d/1.1e-5)**.687))))-va
        print(P,'straty',s,'ciecz %.0f ml/min |'%(l*6e7),' | '.join(o),'| dp %.1f Pa = %.1f mm; przelew nad krawedzia %.1f mm; kropla %.2f mm'%(dp,dp/rl/g*1e3,h*1e3,brentq(f,1e-5,.02)*1e3))
    for lim in (.6,.7,.8):
        def m(P): q,l=stan(P); return max(W(q/a,l/a,D) for n,a,D in miejsca(ki,da,RI,okno,0)[1:])-lim
        print('granica Wallisa',lim,'-> moc %.0f W'%brentq(m,500,60000))
