import numpy as np, warnings; warnings.filterwarnings('ignore')
from thermo.interaction_parameters import IPDB
from thermo.nrtl import NRTL
from thermo.uniquac import UNIQUAC
from thermo.wilson import Wilson
from thermo.unifac import UNIFAC, DOUFSG, DOUFIP2016
from thermo import Chemical
from scipy.optimize import brentq
n=['ethanol','water','methanol','acetaldehyde','ethyl acetate','1-propanol','2-methyl-1-propanol','3-methyl-1-butanol']
c=[Chemical(i) for i in n]; cas=[i.CAS for i in c]; vp=[i.VaporPressure for i in c]
g=[i.UNIFAC_Dortmund_groups for i in c]
def ipm(t,k):
    m=np.zeros((8,8))
    for i in range(8):
        for j in range(8):
            if i!=j and IPDB.has_ip_specific(t,[cas[i],cas[j]],k): m[i,j]=IPDB.get_ip_specific(t,[cas[i],cas[j]],k)
    return m
nb,na=ipm('ChemSep NRTL','bij'),ipm('ChemSep NRTL','alphaij')
ub=ipm('ChemSep UNIQUAC','bij'); wb=ipm('ChemSep Wilson','bij')
from thermo.unifac import UNIFAC_RQ
rs=[i.UNIFAC_R for i in c]; qs=[i.UNIFAC_Q for i in c]
def G(kind,T,z):
    z=list(z)
    if kind=='UD': return np.array(UNIFAC.from_subgroups(T=T,xs=z,chemgroups=g,version=1,interaction_data=DOUFIP2016,subgroups=DOUFSG).gammas())
    if kind=='NRTL': return np.array(NRTL(T=T,xs=z,tau_bs=nb.tolist(),alpha_cs=na.tolist()).gammas())
    if kind=='UQ': return np.array(UNIQUAC(T=T,xs=z,rs=rs,qs=qs,tau_bs=ub.tolist()).gammas())
    if kind=='W': return np.array(Wilson(T=T,xs=z,lambda_bs=wb.tolist()).gammas())
def K(kind,x,P=101325.):
    z=np.full(8,1e-9); z[0]=max(x,1e-9); z[1]=max(1-x,1e-9); z/=z.sum()
    f=lambda T: G(kind,T,z)*np.array([v(T) for v in vp])/P
    T=brentq(lambda T:(f(T)*z).sum()-1,300,400); return T-273.15,f(T)
if __name__=='__main__':
    # doswiadczalne x-y (Gmehling/Onken, 1 atm; tabela podrecznikowa Perry/Carey-Lewis)
    exp=[(.0190,.1700,95.5),(.0721,.3891,89.0),(.0966,.4375,86.7),(.1238,.4704,85.3),(.1661,.5089,84.1),(.2337,.5445,82.7),(.2608,.5580,82.3),(.3273,.5826,81.5),(.3965,.6122,80.7),(.5079,.6564,79.8),(.5198,.6599,79.7),(.5732,.6841,79.3),(.6763,.7385,78.74),(.7472,.7815,78.41),(.8943,.8943,78.15)]
    for k in ['UD','NRTL','UQ','W']:
        e=[];
        for x,y,T in exp:
            t,kk=K(k,x); e.append((kk[0]*x-y,t-T))
        e=np.array(e); print(k,'dy',np.round(e[:,0],4),'rms',np.sqrt((e[:,0]**2).mean()).round(4),'dT rms',np.sqrt((e[:,1]**2).mean()).round(2))
        try:
            az=brentq(lambda x:K(k,x)[1][0]-1,.7,.99); print('  azeotrop x=%.4f'%az, 'alfa(0.85,0.872)',[round(float((lambda q:q[0]/q[1])(K(k,x)[1])),4) for x in (.8,.85,.872)])
        except Exception as ex: print(ex)
    print('K skladnikow sladowych'); print(' x     '+' '.join(s[:9].rjust(9) for s in n[2:]))
    for x in [.001,.01,.03,.05,.1,.2,.3,.4,.5,.6,.7,.8,.87]:
        for k in ['UD','UQ','NRTL','W']: print(k.rjust(5),x,' '.join('%9.3f'%v for v in K(k,x)[1][2:]))
