
import numpy as np, math
from scipy.optimize import lsq_linear
R=30.25; SIG=.0174; RHOL=749.; RHOV=1.48; LC=math.sqrt(SIG/RHOL/9.81)*1e3
# warianty: b grubosc obreczy, H wysokosc obreczy, t dlugosc zabka od linii giecia, off naddatek przed wcieciem, kat od poziomu, n zabkow
W={'pasek 3x1,5':dict(b=1.5,H=3.,t=0,off=0,kat=0,n=0),'zabki 45':dict(b=.5,H=3.,t=3.5,off=.5,kat=45,n=30),'zabki 60':dict(b=.5,H=3.,t=3.5,off=.5,kat=60,n=30)}
def geom(b,H,t,off,kat,n):
    c=math.cos(math.radians(kat)); s=math.sin(math.radians(kat)); czub=b+t*c; r=np.linspace(0,R,200001); d=R-r
    f=np.where(d<b,1.,0.)
    if n:
        u=(d-b)/max(c,1e-9); f=np.where((u>=0)&(u<=off),1.,f); f=np.where((u>off)&(u<=t),1-(u-off)/(t-off),f)
    phi=1-np.trapezoid(f*2*r,r)/R**2
    return dict(czub=czub,wys=H+t*s,opad=t*s,phi=phi,phi_wen=(1-czub/R)**2,podz=2*math.pi*(R-b)/n if n else 0)
def szczelina(Dfree,b=1.5,D=60.5,przer=2.35,n=181,owal=0.,faza=0.):
    """najwieksza szczelina po wlozeniu do rury o owalu +-owal [mm] na promieniu"""
    Rc=(D-b)/2; R0=(Dfree-b)/2; al=math.pi-przer/(2*Rc); t=np.linspace(-al,al,n); h=t[1]-t[0]
    A=np.zeros((n-2,n))
    for i in range(n-2): A[i,i:i+3]=[1/h**2,-2/h**2+1,1/h**2]
    c=Rc**2*(1/Rc-1/R0); u=owal*np.cos(2*(t-faza))
    g=lsq_linear(A,-c*np.ones(n-2)-3*owal*np.cos(2*(t[1:-1]-faza)),bounds=(0,5),tol=1e-12,max_iter=2000).x
    return t,g
def limit(phi_z,liq,X=None):
    """najwieksza para V (wzgledem pustego przekroju) przy pelnym powrocie; strefy o udziale przekroju phi_z i udziale cieczy liq; kryterium sqrt(v)+s*sqrt(l)=1, para sama wybiera droge"""
    s=math.sqrt(math.sqrt(RHOV/RHOL)); V=.6
    for _ in range(200):
        q=np.maximum(1-s*np.sqrt(V*np.array(liq)/np.array(phi_z)),0)**2; V=.5*V+.5*(np.array(phi_z)*q).sum()
    return V
def strefy(phi,czub,w,zeb,dp=3.8):
    """przekroj na wysokosci czubkow: rdzen i pas szerokosci dp, na ktory pada zebrana ciecz"""
    r1=R-czub; r2=r1-dp; ap=(r1**2-r2**2)/R**2; ar=phi-ap; L=1-w
    return [ar,ap],[L*ar/phi,L*ap/phi+w*zeb]
