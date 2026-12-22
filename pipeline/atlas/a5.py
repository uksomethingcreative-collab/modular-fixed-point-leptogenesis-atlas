"""The A5 modular fixed-point cases I-IX (Shang, Lu, Ding and King, arXiv:2601.09598) as atlas models.

Numbers copied verbatim from a5-modular-leptogenesis commit 1221b18 (code/a5_cases.py, code/a5_cases_extra.py)
by a script, so that gate 1 tests the pipeline on exactly A5's inputs.
"""
import numpy as np
from .model import TwoRHNModel
pi=np.pi; e=lambda x: np.exp(1j*pi*x)
cases={
 'II':  dict(Ya=[1,0.148*e(-4/5),2.140*e(4/5)], Ys=[1,1.144*e(4/5),1.144*e(-4/5)], L='3', P='231', eta=1.313, r=0.609, ma=7.596,
            pred=dict(s12=0.305,s13=0.02233,s23=0.485,d=1.019,m2=8.589,m3=50.314,mbb=3.213)),
 'III': dict(Ya=[1,0.685*e(2/5),1.560*e(3/5)], Ys=[1,-0.437,-0.437], L='3', P='231', eta=1.331, r=1.047, ma=11.223,
            pred=dict(s12=0.305,s13=0.02233,s23=0.512,d=1.155,m2=8.576,m3=50.324,mbb=3.521)),
 'VII': dict(Ya=[1,1.560*e(-3/5),0.685*e(-2/5)], Ys=[1,-0.437,-0.437], L='3', P='312', eta=0.670, r=1.050, ma=11.219,
            pred=dict(s12=0.305,s13=0.02231,s23=0.487,d=1.844,m2=8.596,m3=50.309,mbb=3.521)),
 'VIII':dict(Ya=[1,-0.558,-0.316], Ys=[1,0.855*e(-3/5),0.585*e(-2/5)], L="3'", P='321', eta=0.328, r=0.230, ma=37.369,
            pred=dict(s12=0.305,s13=0.02244,s23=0.575,d=1.197,m2=8.571,m3=50.327,mbb=3.602)),
 'IX':  dict(Ya=[1,0.685*e(2/5),1.560*e(3/5)], Ys=[1,-0.437,-0.437], L='3', P='321', eta=1.686, r=1.113, ma=10.899,
            pred=dict(s12=0.305,s13=0.02222,s23=0.514,d=1.981,m2=8.597,m3=50.308,mbb=3.215)),
}
Ul={'3':np.array([[0.795*e(4/5),0.429*e(4/5),0.429*e(-1/5)],[0.429*e(-2/5),0.897*e(3/5),0.103*e(3/5)],[0.429,0.103,0.897]]),
    "3'":np.array([[0.695*e(-2/5),0.695*e(3/5),0.188*e(-2/5)],[0.594*e(1/5),0.406*e(1/5),0.695*e(-4/5)],[0.406,0.594,0.695]])}
cases_extra={
 'I':  dict(Ya=[1,(-3+11j)/(13*np.sqrt(2)),(-3+11j)/(13*np.sqrt(2))], Ys=[1,0.239,-2.090], L='3', P='321', eta=1.223, r=0.090, ma=26.749,
            pred=dict(s12=0.295,s13=0.02221,s23=0.486,d=1.381,m2=8.577,m3=50.323,mbb=3.591), chi2=1.889),
 'IV': dict(Ya=[1,-0.558,-0.316], Ys=[1,0.585*e(4/5),0.855*e(1/5)], L="3'", P='321', eta=1.348, r=0.169, ma=38.658,
            pred=dict(s12=0.303,s13=0.02231,s23=0.456,d=1.438,m2=8.578,m3=50.323,mbb=3.642), chi2=3.553),
 'V':  dict(Ya=[1,0.148*e(4/5),2.140*e(-4/5)], Ys=[1,0.585*e(2/5),0.855*e(3/5)], L='3', P='231', eta=1.177, r=0.749, ma=8.457,
            pred=dict(s12=0.295,s13=0.02238,s23=0.512,d=1.616,m2=8.603,m3=50.302,mbb=3.606), chi2=9.320),
 'VI': dict(Ya=[1,0.558*e(1/5),0.316*e(-1/5)], Ys=[1,0.585*e(2/5),0.855*e(3/5)], L="3'", P='231', eta=0.652, r=0.169, ma=38.658,
            pred=dict(s12=0.303,s13=0.02232,s23=0.544,d=1.562,m2=8.572,m3=50.326,mbb=3.641), chi2=13.837),
}

_all=dict(cases); _all.update(cases_extra)
MODELS={k: TwoRHNModel(name=k, y_atm=np.array(c['Ya'],complex), y_sol=np.array(c['Ys'],complex), Ul=Ul[c['L']],
                       m_a=c['ma'], r=c['r'], eta=c['eta'], pred=c['pred'], source='arXiv:2601.09598')
        for k,c in _all.items()}
