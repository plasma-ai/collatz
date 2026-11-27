"""Seek uniform sparse-gap returns by exact capture in the -5 cycle.

The test uses a different fixed original source for each initial chart. If
the rational reference is already in the -5 cycle by 18-k steps, the full
W_S update is identical for every S>=6. This is an exact infinite-alphabet
criterion; the finite search for charts itself is not exhaustive.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from carry_checks import ev, require

HERE = Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)
CYCLE = {F(-5), F(-7), F(-10)}


def update(k, p, delta, q, size=6):
    qk, word = ev.rational_run(q, 3*size-k)
    e = delta+word.count('1')-2*size
    value, tail = ev.rational_run(qk-5*p*F(3)**e, k+1)
    return e+tail.count('1'), value


def uniform(k, q):
    return ev.rational_run(q, 18-k)[0] in CYCLE


def d2(q):
    q = F(q)
    if not q:
        return 1000000
    u, v = abs(q.numerator), q.denominator
    return (u & -u).bit_length()-(v & -v).bit_length()


def walk(k, p, q):
    delta, seen, states = 0, {}, []
    for i in range(120):
        if (delta, q) in seen:
            return states, seen[(delta, q)]
        if not uniform(k, q):
            return None
        seen[(delta, q)] = i
        states.append((delta, q))
        following = update(k, p, delta, q)
        require(following == update(k, p, delta, q, 7), '3-period extrapolation check')
        delta, q = following
        if abs(delta)>1000 or abs(q.numerator).bit_length()>10000:
            return None
    return None


def main():
    charts, seeds = [], 0
    source_floor = ev.seed(ev.Q)
    for k in (4, 6, 8, 10, 12):
        refs = [F(-u) for u in range(1, 301) if uniform(k, F(-u))]
        for p in range(1, min(1 << k, 128), 2):
            for q in refs:
                seeds += 1
                answer = walk(k, p, q)
                if answer is None:
                    continue
                states, cycle_at = answer
                a = F(p, 1 << k)
                depth_floor = min(18-k, d2(q+1))
                slope = a*F(3**ev.Q.count('1'), 1 << len(ev.Q))
                intercept = a*F(ev.deposit(ev.Q), 1 << len(ev.Q))+4*a+q+1
                ratio = max(slope, slope+intercept/(source_floor+1))
                price_bound = ratio**9*F(2)**(8*(4-depth_floor))
                minimum_output = slope*(source_floor+1)+intercept-1
                charts.append(dict(k=k, p=p, q=str(q), states=len(states), cycle_at=cycle_at,
                                   cycle=[[d,str(r)] for d,r in states[cycle_at:]],
                                   source_depth_floor=depth_floor, paid_on_Q=price_bound<1,
                                   positive_on_Q=minimum_output>0,
                                   price_bound=str(price_bound)))
    result = dict(seeds=seeds, charts=len(charts),
                  paid=sum(r['paid_on_Q'] and r['positive_on_Q'] for r in charts), rows=charts)
    (HERE/'attack_atlas.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='rows'}, indent=2))
    print(json.dumps([{k:v for k,v in r.items() if k!='price_bound'} for r in charts[:20]], indent=2))


if __name__ == '__main__':
    main()
