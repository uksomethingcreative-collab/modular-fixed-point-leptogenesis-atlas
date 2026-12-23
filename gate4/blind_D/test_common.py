import numpy as np
from common import *
def pdg(t12,t13,t23,d,a21=0,a31=0):
    s12,c12=np.sin(t12),np.cos(t12);s13,c13=np.sin(t13),np.cos(t13);s23,c23=np.sin(t23),np.cos(t23);e=np.exp(1j*d)
    U=np.array([[c12*c13,s12*c13,s13/e],[-s12*c23-c12*s23*s13*e,c12*c23-s12*s23*s13*e,s23*c13],[s12*s23-c12*c23*s13*e,-c12*s23-s12*c23*s13*e,c23*c13]])
    return U@np.diag([1,np.exp(1j*a21/2),np.exp(1j*a31/2)])
for mo in ['NO','IO']:
    U=pdg(*np.radians([33.,8.5,48.,250.]),1.,2.)
    ms=[0.01,0.0137,0.052] if mo=='NO' else [0.05,0.0507,0.01]
    m=U@np.diag(ms)@U.T
    o=observables(m); print(mo,o['ordering'],o['th12'],o['th13'],o['th23'],o['delta'])
M=np.random.randn(3,3)+1j*np.random.randn(3,3);M=M+M.T
W,s,c=takagi(M);print(s,c)
