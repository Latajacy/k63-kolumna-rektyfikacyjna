# Przyleganie paska zwinietego na srednice Dfree i wlozonego do rury D (pret sprezysty bez tarcia, idealnie okragly).
import numpy as np
from scipy.optimize import lsq_linear
def szczelina(Dfree,b=1.5,D=60.5,L=183.,n=181):
    Rc=(D-b)/2; R0=(Dfree-b)/2; al=L/Rc/2; t=np.linspace(-al,al,n); h=t[1]-t[0]
    A=np.zeros((n-2,n))
    for i in range(n-2): A[i,i:i+3]=[1/h**2,-2/h**2+1,1/h**2]
    c=Rc**2*(1/Rc-1/R0)
    return t,lsq_linear(A,-c*np.ones(n-2),bounds=(0,5),tol=1e-12,max_iter=2000).x
if __name__=='__main__':
    for Df in (60.8,61.0,61.5,62.0):
        t,g=szczelina(Df); print('zwiniecie %.1f mm: najwieksza szczelina %.3f mm, srednia %.3f mm'%(Df,g.max(),g.mean()))
