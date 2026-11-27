"""Exact finite checks of the paid-bank potential on actual pd reset links."""

from checks import require
import json
import random
import sys
from pathlib import Path


from chain import chain, v2
from orbit import anchors_stretches, orbit_chain, select_chain


def check_seed(n):
    w=orbit_chain(n)
    # orbit_chain stops on x=1; later cycle scores strictly decrease.
    w += [1,0]*2
    states=[n]
    for bit in w:
        x=states[-1]
        require((x & 1)==bit, 'potential: x & 1 == bit')
        states.append((3*x+1)//2 if bit else x//2)
    require(states[-1]==1, 'potential: states[-1] == 1')
    anchors=anchors_stretches(w)
    scores=[3*d-2*c for c,d in anchors]
    pd=[]
    record=-10**30
    for i in range(len(anchors)-1,-1,-1):
        if scores[i]>=record:
            pd.append(i)
            record=scores[i]
    pd.reverse()
    eligible=contracting=0
    for j in range(len(pd)-1):
        i0,i1=pd[j:j+2]
        c,d=anchors[i0]
        cn,dn=anchors[i1]
        G=cn-(c+d)
        Q=3*dn-2*G
        if Q<=0 or min(states[c:cn+1])+1<512:
            continue
        ds,sts,_=select_chain(w,[i0,i1])
        M=(states[c]+1)>>d
        ch=chain(ds,sts,M)
        E=G-ch["o"][0]
        eligible+=1
        if 20*E>=19*d:
            # V'=log2(m')+d'/12 <= V-d/300-d'/120.
            mp=ch["banks"][1]
            require((mp**600 << (55*dn)) <= (M**600 << (48*d)), 'potential: mp ** 600 << 55 * dn <= M ** 600 << 48 * d')
            contracting+=1
    return dict(seed=n,eligible_links=eligible,contracting_links=contracting)


if __name__ == "__main__":
    require(3**12>2**19 and 3**5<2**8, 'potential: 3 ** 12 > 2 ** 19 and 3 ** 5 < 2 ** 8')
    rng=random.Random(3783)
    seeds=[7,27,(1<<64)-1,8*3**40-1]+[(1<<199)|rng.getrandbits(199)|1 for _ in range(6)]
    for n in seeds:
        print(json.dumps(check_seed(n)),flush=True)
    # Multiplier five: a genuine integral chart row with the same positional
    # and large-state local conditions has increasing bank height.
    x=527
    y=3*x+1
    d=v2(y)
    m=y>>d
    xe=(5*x+1)//2
    xn=xe//2
    yn=3*xn+1
    dn=v2(yn)
    mp=yn>>dn
    require([x,xe,xn]==[527,1318,659], 'potential: [x, xe, xn] == [527, 1318, 659]')
    require((d,dn,m,mp)==(1,1,791,989), 'potential: (d, dn, m, mp) == (1, 1, 791, 989)')
    require(y%3==yn%3==1, 'potential: y % 3 == yn % 3 == 1')
    require(4*mp==5*m+1, 'potential: 4 * mp == 5 * m + 1')
    require(min(y,3*xe+1,yn)>=512, 'potential: min(y, 3 * xe + 1, yn) >= 512')
    require(mp>m, 'potential: mp > m')
    print(json.dumps(dict(multiplier_five_countercontrol=[527,1318,659],banks=[m,mp])),flush=True)
