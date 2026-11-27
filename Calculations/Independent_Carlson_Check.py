"""Independent SI mutual inductance cross-check via Carlson symmetric integrals. Requires numpy/scipy. Run from Calculations or any directory. Model only, not measured."""
import math, itertools, csv, json
from pathlib import Path
import numpy as np
from scipy.special import elliprf, elliprd
N=1000; mu=4*math.pi*1e-7; bare=0.127*92**(-2/39)
def calc(D,w,p,alignment='left'):
    q=int(math.floor(w/p+1e-10)); n=np.minimum(q,N-np.arange(math.ceil(N/q))*q)
    r=np.repeat((D/2+(np.arange(len(n))+.5)*p)/1000,n)
    z=np.concatenate([(np.arange(t)-(q-1 if alignment=='left' else t-1)/2)*p/1000 for t in n])
    i,j=np.triu_indices(N,1); m=4*r[i]*r[j]/((r[i]+r[j])**2+(z[i]-z[j])**2)
    # Algebraic identity K-E=m*RD/3; avoids reusing the R04 K/E evaluation.
    M=mu*np.sqrt(r[i]*r[j])*np.sqrt(m)*(2*elliprd(0,1-m,1)/3-elliprf(0,1-m,1))
    Ls=mu*r*(np.log(8*r/(bare/2000))-1.75)
    length=float(2*math.pi*r.sum()); L=float((2*M.sum()+Ls.sum())*1000)
    return dict(OD_mm=D,width_mm=w,pitch_mm=p,alignment=alignment,turns_per_layer=q,layers=len(n),length_m=length,L_mH=L,NA_m2turn=float(np.pi*(r*r).sum()),OD_after_mm=D+2*len(n)*p,turn_centroid_mm=float(z.mean()*1000),R25_vendor_low=length*1.984*1.01965,R25_vendor_high=length*2.237*1.01965)
rows=[calc(31.75,15.875,.112),calc(31.75,15.875,.112,'center')]+[calc(D,w,p) for D,w,p in itertools.product([31.65,31.85],[15.625,16.125],[.107,.113,.119])]
# This is a sampled sensitivity study, not proven global extrema.
summary={'nominal':rows[0],'centered_last_layer':rows[1],'sampled_min_length_m':min(r['length_m'] for r in rows[2:]),'sampled_max_length_m':max(r['length_m'] for r in rows[2:]),'sampled_min_L_mH':min(r['L_mH'] for r in rows[2:]),'sampled_max_L_mH':max(r['L_mH'] for r in rows[2:]),'sampled_min_R25_ohm':min(r['R25_vendor_low'] for r in rows[2:]),'sampled_max_R25_ohm':max(r['R25_vendor_high'] for r in rows[2:])}
out=Path(__file__).parent
with (out/'Independent_Check_R05.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
(out/'Independent_Check_R05.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
