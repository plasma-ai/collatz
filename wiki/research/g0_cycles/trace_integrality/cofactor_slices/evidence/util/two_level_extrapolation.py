"""Exact rank audit of two-level extrapolation and one convex repair.

Fixed retained sources only.  All checks raise explicitly under -O.  The
rational q59 fixture is not presented as an ordinary integer source.
"""

from fractions import Fraction as Q
from pathlib import Path
import json

from cut_amplitudes import check, data, period
from cofactor_projection import canonical

HERE = Path(__file__).resolve().parents[1]
OUTPUT = HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)


def two_levels(e):
    K = len(e)
    for r in range(1, K):
        f = e[r:] + e[:r]
        H = [0]
        for x, y in zip(e[:-1], f[:-1]):
            H.append(H[-1] + y-x)
        if len(set(H)) != 2:
            continue
        low, high = min(H), max(H)
        g = high-low
        chi = tuple((h-low)//g for h in H)
        yield r, f, H, g, chi


def images(m, b, e):
    D, _, xs = data(m, b, e)
    K = len(e)
    for r, f, H, g, chi in two_levels(e):
        # The two signs of f-e occur.  These bounds cover every positive
        # word v_i=e_i+s*(chi_(i+1)-chi_i), including extrapolations.
        lo = max(1-e[i] for i in range(K) if chi[(i+1)%K] > chi[i])
        hi = min(e[i]-1 for i in range(K) if chi[(i+1)%K] < chi[i])
        for s in range(lo, hi+1):
            v = tuple(e[i]+s*(chi[(i+1)%K]-chi[i]) for i in range(K))
            check(min(v) >= 1 and sum(v) == sum(e), 'every legal word')
            _, _, ys = data(m, b, v)
            a0 = (Q(2)**g-Q(2)**s)/(2**g-1)
            a1 = (Q(2)**s-1)/(2**g-1)
            for i in range(K):
                # Relative rotated forcing has profile H_i; normalizing
                # chi instead contributes the same common scalar.
                paired = xs[(i+r)%K]
                predicted = (a0*xs[i]+a1*Q(2)**(g*chi[i])*paired)/Q(2)**(s*chi[i])
                check(predicted == ys[i], 'full source-state binomial identity')
                check(m*ys[i]+b == 2**v[i]*ys[(i+1)%K], 'literal rational row')
            outside = s < 0 or s > g
            if outside and period(e) == K and len(set(xs)) == K:
                check(period(v) == K, 'extrapolation preserves primitive period')
                check(max(ys) > max(xs), 'extrapolation strictly raises maximum')
            if s != 0 and s != g and 0 < s < g and len(set(xs)) == K:
                check(max(ys) < max(xs), 'strict convex maximum decrease')
            if (s == -g or s == 2*g) and all(x.denominator == 1 for x in xs):
                check(all(y.denominator == 1 for y in ys),
                      'dyadic reflection preserves full admission')
            yield dict(rotation=r,g=g,s=s,profile=H,word=v,states=ys,
                       integral=all(y.denominator == 1 for y in ys),
                       rank=(period(v),max(ys)),outside=outside)


def run_source(src):
    m, b, e = src['m'], src['b'], tuple(src['e'])
    _, _, xx = data(m, b, e)
    sign = 1 if xx[0] > 0 else -1
    b *= sign
    xs = tuple(sign*x for x in xx)
    rank = (period(e),max(xs))
    first = list(images(m,b,e))
    reflection = {canonical(r['word']):r for r in first
                  if r['s'] in (-r['g'], 2*r['g'])}
    repaired = {}
    rational_repairs = {}
    repair_tests = 0
    for r in reflection.values():
        for t in images(m,b,r['word']):
            if not (0<t['s']<t['g']):
                continue
            repair_tests += 1
            if t['rank']<rank and t['rank'][0]>1:
                rational_repairs.setdefault(canonical(t['word']),dict(first=r,second=t))
            if t['integral'] and t['rank']<rank and t['rank'][0]>1:
                repaired.setdefault(canonical(t['word']),dict(first=r,second=t))
    return dict(m=m,b=b,e=e,source=xs,source_rank=rank,
                two_level_shifts=sum(1 for _ in two_levels(e)),
                legal_images=len(first),outside=[r for r in first if r['outside']],
                reflections=len(reflection),convex_repair_tests=repair_tests,
                rational_descending_composites=list(rational_repairs.values()),
                descending_composites=list(repaired.values()))


def main():
    srcs=json.loads((HERE/'assets/inputs.json').read_text())
    srcs += [dict(m=3,b=1,e=[2]),dict(m=3,b=1,e=[1,2,1,2,1,3])]
    records=[run_source(s) for s in srcs]
    q59=records[-1]
    check(min(q59['source'])==Q(217,59),'named q59 source')
    a=next(r for r in q59['outside'] if r['word']==(1,2,1,1,1,4))
    b=next(r for r in q59['outside'] if r['word']==(1,1,1,2,1,4))
    check(a['states'][0]==Q(185,59) and b['states'][0]==Q(149,59),
          'reflected starting values')
    # A direct binary-only proof is checked on every fixed binary input.
    for rec in records:
        if set(rec['e']) <= {1,2}:
            check(not rec['outside'],'no nonidentity legal binary extrapolation')
    (OUTPUT/'two_level_extrapolation.json').write_text(json.dumps(records,indent=2,default=str)+'\n')
    print('PASS: fixed sources',len(records),'legal extrapolations',
          sum(len(r['outside']) for r in records),
          'convex repair tests',sum(r['convex_repair_tests'] for r in records),
          'descending composite pairs',sum(len(r['descending_composites']) for r in records))
    print('q59 source rank',q59['source_rank'],'reflected ranks',a['rank'],b['rank'])
    for r in records:
        if r['outside']:
            print('outside source',r['m'],r['b'],r['e'],
                  'count',len(r['outside']),'composites',len(r['descending_composites']))


if __name__=='__main__':
    main()
