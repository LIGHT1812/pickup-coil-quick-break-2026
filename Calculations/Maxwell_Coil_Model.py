"""MIL pickup coil R04 – theoretical model only. Requires numpy and scipy.
Run: python Maxwell_Coil_Model.py
"""
import math, json
import numpy as np
from scipy.special import ellipk, ellipe
N=1000; D=31.75; w=15.875; p=0.112; d=0.127*92**((36-38)/39)
q=int(w/p); k=math.ceil(N/q); r=[]; z=[]
for j in range(k):
    n=min(q,N-j*q)
    r.extend([(D/2+(j+0.5)*p)/1000]*n)
    z.extend((np.arange(n)-(q-1)/2)*p/1000)
r=np.asarray(r); z=np.asarray(z); mu=4*np.pi*1e-7
length=2*np.pi*r.sum(); A=np.pi*d*d/4; R20=0.017241*length/A; R25=R20*1.01965
ri=r.mean()/0.0254; b=k*p/25.4; wi=w/25.4
Lw=0.8*ri**2*N*N/(6*ri+9*wi+10*b)/1000
x,y=np.triu_indices(N,1); m=4*r[x]*r[y]/((r[x]+r[y])**2+(z[x]-z[y])**2); K=np.sqrt(m)
M=mu*np.sqrt(r[x]*r[y])*((2/K-K)*ellipk(m)-2*ellipe(m)/K)
Ls=mu*r*(np.log(8*r/(d/2000))-1.75)
Lm=(Ls.sum()+2*M.sum())*1000
print(json.dumps(dict(N=N,turns_per_layer=q,layers=k,wire_bare_mm=d,wire_length_m=float(length),R20_ohm=float(R20),R25_ohm=float(R25),L_Wheeler_mH=float(Lw),L_Maxwell_mH=float(Lm),NA_m2turn=float(np.pi*(r*r).sum()),pairs=len(M)),indent=2))
