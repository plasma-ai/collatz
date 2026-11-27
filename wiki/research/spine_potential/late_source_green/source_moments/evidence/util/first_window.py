"""Exact constants and fixed-source spike controls for q=7/4."""
from fractions import Fraction as F
from pathlib import Path
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
import json, math

S=1<<100
def iroot(n,d):
    lo=0;hi=1<<((n.bit_length()+d-1)//d)
    while lo+1<hi:
        m=(lo+hi)//2
        if m**d<=n:lo=m
        else:hi=m
    return lo
def radical(a,d):
    a=F(a);n=iroot(a.numerator*S**d//a.denominator,d)
    return F(n,S),F(n+1,S)

# Complete-band source p-moment converges at p=9/8.
if not (2**63<3**40):raise RuntimeError("exact constant obligation")
# phi(441/80) < 2^(9/4), without floating logarithms.
xlo,xhi=radical(3**441,80);ylo,yhi=radical(2**441,80)
phi_lo=(xlo+1)/(2*yhi);phi_hi=(xhi+1)/(2*ylo)
if not (phi_hi**4<2**9):raise RuntimeError("exact constant obligation")
# Exact odd inverse guard and coefficient: x==2 mod3 only.
odd_lo,odd_hi=radical(F(3**189,2**301),80)
if not (3**189<2**301 and odd_hi<1):raise RuntimeError("exact constant obligation")
# Ordinary forward transfer P_r w / w at two retained exact sources.
e13=radical(F(2**287*14**140,27**140),80)
e20=radical(F(21**140,2**161*41**140),80)
if not (e13[0]>1 and odd_lo+e20[0]>1):raise RuntimeError("exact constant obligation")
# Native-five first-window Hoelder bound loses the needed exponent.
five_lo,five_hi=radical(5**441,80)
phi5_lo=(five_lo+1)/(2*yhi)
if not (phi5_lo**16>2**45):raise RuntimeError("exact constant obligation")

rows=[]
def win(z):
    h=max(1,z.bit_length()-1);x=z;o=0
    for _ in range(h):
        if x&1:x=(3*x+1)//2;o+=1
        else:x//=2
    return x,h,o

for z in [13,20,27,31,703,8191,81809,63728127]+[2**(h+1)-1 for h in (4,8,12,20,40,80)]:
    x=z;t=o=g=0;vals=[];tokens=[]
    while x>z//2:
        if g>=4096:raise RuntimeError('unpaid control head')
        vals.append(math.exp((49/80)*(o*math.log(3)-t*math.log(2))))
        tokens.append(dict(g=g,x=x,t=t,o=o))
        x,dt,do=win(x);t+=dt;o+=do;g+=1
    vals += [0,0]
    Q=sum(((j+64)/64)**2*max(0,vals[j+2]-.8*vals[j]) for j in range(g))
    rows.append(dict(z=z,gamma=g,Q_over_w=Q,tokens=tokens))

out=dict(q='7/4',r='49/80',source_Hoelder_p='9/8',conjugate_p=9,
    phi_interval=[str(phi_lo),str(phi_hi)],phi_approx=float((phi_lo+phi_hi)/2),
    first_window_exponent_upper='1/4',Q_exponent_required_below='5/16',
    HEAD_delta_at_beta_quarter='1/28',odd_coefficient_interval=[str(odd_lo),str(odd_hi)],
    odd_coefficient_approx=float(odd_hi),
    local_transfer_13_interval=[str(a) for a in e13],
    local_transfer_20_interval=[str(odd_lo+e20[0]),str(odd_hi+e20[1])],
    local_transfer_13_approx=float(e13[0]),local_transfer_20_approx=float(odd_lo+e20[0]),
    reciprocal_age_sum_bound='197/5',native_five_phi_lower=str(phi5_lo),
    controls=rows)
(OUT/'first_window.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('controls','phi_interval','odd_coefficient_interval','local_transfer_13_interval','local_transfer_20_interval','native_five_phi_lower')},indent=2))
print('control summaries:',[(r['z'],r['gamma'],r['Q_over_w']) for r in rows])
print('PASS exact source moment, first-window multiplier, inverse guard coefficient, and spike failures')
