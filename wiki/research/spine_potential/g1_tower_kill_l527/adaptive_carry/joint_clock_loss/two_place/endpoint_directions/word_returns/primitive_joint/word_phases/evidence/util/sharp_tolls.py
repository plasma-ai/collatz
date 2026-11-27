"""A phase-consistent formal deep ramp saturating the raw toll exponent.

Each finite prefix is realized by its own least positive source. No one
positive integer realizing the infinite word is asserted or inferred.
"""
from checks import require, OUT, BASE, ROOT
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).resolve().parent
from phase_tests import toll,val2


def greedy_gap(g,q):
    w = [0]
    while len(w)<g:
        t = len(w)
        r = min(g-t-1, (q+2*t-1)//3)
        require(r>=0, 'r >= 0')
        w.extend([1]*r)
        w.append(0)
    require(len(w)==g and w[0]==w[-1]==0, 'len(w) == g and w[0] == w[-1] == 0')
    top = depth = 0
    for t in range(g-1,-1,-1):
        depth=depth+1 if w[t] else 0
        top=max(top,3*depth-2*t)
    require(top<q, 'top < q')
    return w,top


def build(count,d0=16,doubling=False):
    es = []
    n=s=toll_prefix=0
    source_prefixes=[]
    for i in range(count):
        d,dn=(d0*2**i,d0*2**(i+1)) if doubling else (d0+i,d0+i+1)
        qfloor=math.isqrt(dn)
        g=(3*dn-qfloor)//2
        q=3*dn-2*g
        require(qfloor<=q<=qfloor+1 and 0<q<=5*d, 'qfloor <= q <= qfloor + 1 and 0 < q <= 5 * d')
        w,top=greedy_gap(g,q)
        a,o=toll(w)
        k,dd=g+dn,d+o
        even=g-o
        require(3**o<=a<3**g, '3 ** o <= a < 3 ** g')
        require((5**max(0,even-2)) <= g*(3**max(0,even-2)), '5 ** max(0, even - 2) <= g * 3 ** max(0, even - 2)')
        toll_prefix=3**dd*toll_prefix+(a << n)
        n+=k; s+=dd
        m=(((1 << n)-toll_prefix)*pow(3,-s,1 << (n+1)))%(1 << (n+1))
        require(m>0 and m&1, 'm > 0 and m & 1')
        if source_prefixes:
            old=source_prefixes[-1]
            require(m>=old['M'] and (m-old['M'])%(1 << (old['N']+1))==0, "m >= old['M'] and (m - old['M']) % (1 << old['N'] + 1) == 0")
        source_prefixes.append(dict(j=i+1,N=n,S=s,M=m,
                                    log2_M=math.log2(m),source_bits=m.bit_length()))
        es.append(dict(d=d,dn=dn,G=g,Q=q,internal_top=top,D=dd,K=k,A=a,o=o,
                       even_letters=even,pd_min=(q+4)//5,word=''.join(map(str,w)),
                       toll_exponent=math.log2(a)/k))
    m=source_prefixes[-1]['M']
    x=(m << d0)-1
    source=x
    banks=[m]
    for e in es:
        require(val2(x+1)==e['d'], "val2(x + 1) == e['d']")
        for _ in range(e['d']):
            require(x&1, 'x & 1')
            x=(3*x+1)//2
        for bit in map(int,e['word']):
            require(x&1==bit, 'x & 1 == bit')
            x=(3*x+1)//2 if bit else x//2
        require(val2(x+1)==e['dn'], "val2(x + 1) == e['dn']")
        mn=(x+1)>>e['dn']
        require(mn&1 and (mn << e['K'])==3**e['D']*banks[-1]+e['A'], "mn & 1 and mn << e['K'] == 3 ** e['D'] * banks[-1] + e['A']")
        banks.append(mn)
    require((banks[-1] << n)==3**s*m+toll_prefix, 'banks[-1] << n == 3 ** s * m + toll_prefix')
    return dict(d0=d0,doubling=doubling,edges=es,N=n,S=s,prefix_toll=toll_prefix,M=m,
                original_integer=str(source),banks=banks,source_prefixes=source_prefixes,
                full_source_price_log2=math.log2(m)+sum(math.log2(e['A']) for e in es),
                scope='finite prefix realizers of one formal H1 word; source changes with prefix')


def main():
    chain=build(64)
    geometric=build(6,d0=8,doubling=True)
    # Large local words test the asymptotic constant without a huge orbit search.
    asymptotics=[]
    for dn in (64,256,1024,4096,16384):
        qfloor=math.isqrt(dn)
        g=(3*dn-qfloor)//2
        q=3*dn-2*g
        w,top=greedy_gap(g,q)
        a,o=toll(w)
        require(3**o<=a<3**g and top<q, '3 ** o <= a < 3 ** g and top < q')
        asymptotics.append(dict(dn=dn,G=g,Q=q,K=g+dn,even_letters=g-o,
            toll_exponent=math.log2(a)/(g+dn),
            lower_exponent=o*math.log2(3)/(g+dn),target=3*math.log2(3)/5))
    result=dict(chain=chain,geometric=geometric,asymptotics=asymptotics)
    (OUT / 'sharp_tolls.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(prefix_checks=len(chain['edges']),N=chain['N'],S=chain['S'],
         source_bits=chain['M'].bit_length(),
         geometric_prefix=dict(N=geometric['N'],S=geometric['S'],
             source_bits=geometric['M'].bit_length(),
             last_clock=geometric['edges'][-1]['K'],
             preceding_clock=geometric['N']-geometric['edges'][-1]['K']),
         source_changed_at_every_extension=all(b['M']>a['M'] for a,b in
             zip(chain['source_prefixes'],chain['source_prefixes'][1:])),
         asymptotics=asymptotics),indent=2))


if __name__=='__main__':
    main()
