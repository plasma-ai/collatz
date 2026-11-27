"""First test of the source denominator cut; no seed or orbit scan."""
from paths import ASSETS, write_result
from pathlib import Path
from math import gcd, lcm
import sys
import json

from paths import JC
BASE = JC / 'util'
sys.path.insert(0,str(BASE))
from joint_square_clock import inspect, factors, need


def order2(d):
    n=lcm(*(p**(a-1)*(p-1) for p,a in factors(d).items()))
    for p in factors(n):
        while n%p==0 and pow(2,n//p,d)==1:
            n//=p
    return n


def cut(d,H):
    # d^64 > 2^(50H+35) is necessary for a single-two doubled event.
    if 64*d.bit_length() <= 50*H+35:
        return True
    return d**64 <= 1 << (50*H+35)


def divisors(fs):
    ds=[1]
    for p,e in fs.items():
        ds=[a*p**j for a in ds for j in range(e+1)]
    return ds


def main():
    # Recompute only the arithmetic order on the existing denominator
    # domain. No seed union, orbit output or cached pass is consumed.
    rows=[]
    near=[]
    count=0
    for d in range(5,100001,2):
        if d%3==0:continue
        count+=1
        o=order2(d)
        if cut(d,o):
            continue
        qi=inspect(d)
        near.append(dict(d=d,H=o,Q=qi['joint_admissible']))
    need(count==33332,'retained domain')
    # Named arithmetic families, not a denominator-cutoff extension.
    # H=27 is the first ternary-power extension of the H=9 denominator.
    # H=37 and H=31 are the mandated guarded and difference-only controls.
    for H in (9,25,27,31,32,37):
        c=(1 << H)-1
        fs=factors(c)
        allowed=[]
        for d in divisors(fs):
            if d<=3 or d%3==0 or any(p%4==3 for p in factors(d)):
                continue
            qi=inspect(d)
            if qi['joint_admissible']:
                allowed.append((d,order2(d),cut(d,H),qi['witness']))
        rows.append(dict(H=H,factorization=fs,Q_divisors=len(allowed),
                         max_Q=max(allowed,default=None),
                         unexcluded=[x for x in allowed if not x[2]]))
    out=dict(standing='author arithmetic first test; not a seed-event or source construction',
             retained_domain=33332,near_boundary=near,arithmetic_families=rows)
    write_result('denominator_cut.json', out)
    print(json.dumps(out,indent=2))

    return out


if __name__=='__main__':main()
