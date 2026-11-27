"""Exact first tests of valuation/normalization repairs on complete words.

The census is finite. Every retained word has its actual positive integer
realizer checked; local pd inequalities are not an infinite H1 certificate.
"""
from checks import require, OUT, BASE, ROOT
from itertools import product
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).resolve().parent
from phase_tests import toll, val2, orbit


def v3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def word_top(w):
    depth = top = 0
    for t in range(len(w)-1, -1, -1):
        depth = depth+1 if w[t] else 0
        top = max(top, 3*depth-2*t)
    return top


def realize(w, a, o, d_override=None, dn_override=None, source_phase=0):
    g = len(w)
    top = word_top(w)
    dn = max(4, (2*g+top)//3+1)
    if dn_override is not None:
        dn = dn_override
    q = 3*dn-2*g
    d = max(4, v3(a)+1, (q+4)//5)
    if d_override is not None:
        d = d_override
    k = g+dn
    modulus = 1 << (k+1)
    m = (((1 << k)-a)*pow(3, -d-o-source_phase, modulus)) % modulus
    while m % 3 == 0:
        m += modulus
    require(m & 1 and m % 3, 'm & 1 and m % 3')
    mraw=3**source_phase*m
    mn, rem = divmod(3**(d+o)*mraw+a, 1 << k)
    require(rem == 0 and mn & 1, 'rem == 0 and mn & 1')
    wn = v3(mn)
    require(wn == v3(a), 'wn == v3(a)')
    x0 = (mraw << d)-1
    x = x0
    for _ in range(d):
        require(x & 1, 'x & 1')
        x = (3*x+1)//2
    for bit in w:
        require(x & 1 == bit, 'x & 1 == bit')
        x = (3*x+1)//2 if bit else x//2
    require(val2(x+1) == dn and (x+1) >> dn == mn, 'val2(x + 1) == dn and x + 1 >> dn == mn')
    require(0 < q <= 5*d and top < q, '0 < q <= 5 * d and top < q')
    xs = orbit(x0)
    ds = [val2(x+1) for x in xs]
    scores = [3*z-2*t for t,z in enumerate(ds)]
    suffix = -10**10
    pd = [False]*len(xs)
    for t in range(len(xs)-1,-1,-1):
        suffix = max(suffix,scores[t])
        pd[t] = scores[t] == suffix
    anchors = [t for t,z in enumerate(ds) if z and pd[t]
               and (t==0 or not xs[t-1] & 1)]
    end = d+g
    return dict(word=''.join(map(str,w)),G=g,o=o,A=a,C=a//3**wn,
                d=d,dn=dn,K=k,D_raw=d+o,D_normalized=d+o+source_phase-wn,
                M=mraw,M_normalized=m,w_initial=source_phase,
                mn_raw=mn,mn_normalized=mn//3**wn,w_next=wn,
                original_integer=str(x0),Q=q,internal_top=top,
                initial_anchor_pd=pd[0],terminal_anchor_pd=pd[end],
                consecutive_pd_anchors=(0 in anchors and end in anchors
                    and anchors.index(end)==anchors.index(0)+1),
                exit_nonpd=not pd[d],
                minimum_pd_depth=min(ds[t] for t in range(end+1) if pd[t]),
                steps_to_one=len(xs)-1)


def main():
    rows = []
    first_13 = None
    first_small_val_failure = None
    total = 0
    for g in range(1,19):
        ws = [(0,)] if g==1 else ((0,)+w+(0,) for w in product((0,1),repeat=g-2))
        by_o = {}
        maxval = (-1,None)
        count = 0
        for w in ws:
            a,o = toll(w)
            e = g-o
            lo = 3**o+(1 << g)-(1 << (o+1))
            hi = ((1 << (e-1))-1)*3**o+(1 << (g-1)) if g>=2 else 1
            require(lo <= a <= hi, 'lo <= a <= hi')
            if o not in by_o:
                by_o[o] = [a,a,lo,hi]
            by_o[o][0] = min(by_o[o][0],a)
            by_o[o][1] = max(by_o[o][1],a)
            val = v3(a)
            if val > maxval[0]:
                maxval = (val,(w,a,o))
            if a//3**val == 13 and first_13 is None:
                first_13 = realize(w,a,o)
            # Candidate borrowed from the all-even LTE bound: v3(A)<=1+log_3 G.
            if 3**max(0,val-1) > g and first_small_val_failure is None:
                first_small_val_failure = realize(w,a,o)
            count += 1
        require(all(lo==emin and hi==emax for emin,emax,lo,hi in by_o.values()), 'all((lo == emin and hi == emax for emin, emax, lo, hi in by_o.values()))')
        total += count
        w,a,o = maxval[1]
        rows.append(dict(G=g,words=count,max_v3=maxval[0],
                         max_witness=dict(word=''.join(map(str,w)),A=a,o=o),
                         extrema_by_odd_count=by_o))
    require(first_13 and first_small_val_failure, 'first_13 and first_small_val_failure')
    deep_13=realize(tuple(map(int,first_13['word'])),first_13['A'],first_13['o'],
                    d_override=64,dn_override=64,source_phase=4)
    require(deep_13['consecutive_pd_anchors'] and deep_13['exit_nonpd'], "deep_13['consecutive_pd_anchors'] and deep_13['exit_nonpd']")
    require(deep_13['minimum_pd_depth']==35, "deep_13['minimum_pd_depth'] == 35")
    result = dict(total_words=total,rows=rows,first_normalized_toll13=first_13,
                  deep_normalized_toll13=deep_13,
                  logarithmic_valuation_counterexample=first_small_val_failure,
                  scope='finite actual controls; exact bounds have separate algebraic proofs')
    (OUT / 'word_phase.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(total_words=total,first_normalized_toll13=first_13,
                         deep_normalized_toll13=deep_13,
                         logarithmic_valuation_counterexample=first_small_val_failure,
                         max_valuation_by_G=[(z['G'],z['max_v3']) for z in rows]),indent=2))


if __name__ == '__main__':
    main()
