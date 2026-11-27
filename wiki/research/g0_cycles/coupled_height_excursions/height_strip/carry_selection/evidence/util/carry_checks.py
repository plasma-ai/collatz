"""Exact author checks of near-source screens and complete signed carries."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json

from tools import Checker

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parents[1]


def need(ok, msg):
    if not CHECKER.check(msg, bool(ok)):
        raise RuntimeError(msg)


def rho(w):
    z, p = 0, 1
    for e in w:
        z = 3 * z + p
        p <<= e
    return z


def cycle(w, d=1):
    den = 2 ** sum(w) - 3 ** len(w)
    x = F(d * rho(w), den)
    xs = []
    for e in w:
        need(x > 0 and x.numerator % 2 and x.denominator % 2,
             'positive odd rational phase')
        xs.append(x)
        x = (3 * x + d) / 2 ** e
    need(x == xs[0], 'literal closure')
    return xs


def profile(w, d=1):
    K, t, a = len(w), len(w) // 2, sum(w) // 2
    need(K == 2 * t and sum(w) == 2 * a, 'even-even')
    x = cycle(w, d)
    h = [sum(w[(i+j) % K] for j in range(t)) - a for i in range(K)]
    ell = [max(-z, 0) for z in h]
    rr = [max(z, 0) for z in h]
    alpha = [w[i] - ell[(i+1) % K] + ell[i] for i in range(K)]
    P = [2 ** ell[i] * x[i] for i in range(K)]
    Q = [2 ** rr[i] * x[(i+t) % K] for i in range(K)]
    S = [p + q for p, q in zip(P, Q)]
    U = [p - q for p, q in zip(P, Q)]
    H = list(map(abs, h))
    need(min(alpha) > 0 and sum(alpha[:t]) == a, 'alpha')
    for i in range(K):
        j = (i+1) % K
        need(2 ** alpha[i] * S[j] == 3 * S[i] + d * (1 + 2 ** H[i]), 'S recurrence')
        need(2 ** alpha[i] * P[j] == 3 * P[i] + d * 2 ** ell[i], 'P recurrence')
        need(S[(i+t) % K] == S[i] and U[(i+t) % K] == -U[i], 'twist')
    return dict(t=t, a=a, D=2**a - 3**t, M=2**a + 3**t,
                x=x, h=h, H=H, alpha=alpha, P=P, Q=Q, S=S, U=U,
                ell=ell, rr=rr)


def min_bound(t, a, d=1):
    """Least B with (3B+d)^t < 2^a B^t; any positive cycle has min < B."""
    def enough(B):
        return (3*B+d)**t < 2**a * B**t
    lo, hi = 0, 1
    while not enough(hi):
        hi *= 2
    while lo+1 < hi:
        mid = (lo+hi)//2
        if enough(mid):
            hi = mid
        else:
            lo = mid
    need(enough(hi) and (hi == 1 or not enough(hi-1)), 'exact minimum bound')
    return hi


def half_cell(t, a, d=1):
    B = min_bound(t, a, d)
    hits = []
    for n in range(1, B, 2):
        x, total, w = n, 0, []
        for _ in range(t):
            b = 3*x+d
            e = (b & -b).bit_length()-1
            x = b >> e
            total += e
            w.append(e)
        if x == n and total == a:
            hits.append((n, w))
    return dict(t=t, a=a, B=B, hits=hits)


def compositions(a, t):
    for cuts in combinations(range(1, a), t-1):
        cuts = (0,) + cuts + (a,)
        yield tuple(cuts[i+1]-cuts[i] for i in range(t))


def carry_table(w, d=1):
    """All full-strip q, exact maximum-path carries, no ansatz on their sign.

    A least q has min(q)=0. This removes only constant shifts, which leave
    the target word unchanged; all lifts are retained in the reported list.
    """
    z = profile(w, d)
    t, a, D = z['t'], z['a'], z['D']
    al, H = z['alpha'][:t], z['H'][:t]
    B = [max(p, q) for p, q in zip(z['P'][:t], z['Q'][:t])]
    b = [d * 2 ** (z['ell'][i] if z['P'][i] > z['Q'][i] else z['rr'][i])
         for i in range(t)]
    C = [2**al[i]*B[(i+1) % t]-3*B[i]-b[i] for i in range(t)]
    need(all(c >= 0 for c in C), 'maximum forcing supersolution')
    rows = []
    for q in product(*(range(h+1) for h in H)):
        v = tuple(al[i]+q[(i+1) % t]-q[i] for i in range(t))
        if min(v) < 1:
            continue
        ys = cycle(v, d)
        R = [2**q[i]*ys[i] for i in range(t)]
        k = [B[i]-R[i] for i in range(t)]
        E = [b[i]+C[i]-d*2**q[i] for i in range(t)]
        for i in range(t):
            need(2**al[i]*k[(i+1)%t] == 3*k[i]+E[i], 'complete carry recurrence')
            need(0 < R[i] < z['S'][i], 'strip bound')
        W, pref = F(0), 0
        for i in range(t):
            W += 3**(t-1-i)*2**pref*E[i]
            pref += al[i]
        need(D*k[0] == W, 'cyclic carry closure')
        good = all(x.denominator == 1 for x in ys)
        if all(x.denominator == 1 for x in B):
            need((k[0].denominator == 1) == good, 'ordinary source carry equivalence')
        rows.append(dict(q=q, v=v, good=good, W=str(W),
                         k=list(map(str, k)), R=list(map(str, R)),
                         E=list(map(str, E)),
                         nonnegative_forcing=min(E) >= 0,
                         nonnegative=min(k) >= 0, interior=any(0<q[i]<H[i] for i in range(t))))
    return dict(t=t, a=a, D=D, alpha=al, H=H, B=list(map(str, B)),
                forcing=list(map(str, b)), C=list(map(str, C)),
                lifts=len(rows), words=len({r['v'] for r in rows}),
                good=[r for r in rows if r['good']],
                carry_integral_non_targets=sum(F(r['k'][0]).denominator == 1 and not r['good']
                                               for r in rows))


def run_checks():
    entries = []
    for line in (HERE/'assets/near_source_words.txt').read_text().splitlines():
        ds, ws = line.split(':')
        d, w = int(ds), tuple(map(int, ws.split()))
        z = profile(w)
        t, K = z['t'], len(w)
        need(all(w != w[i:]+w[:i] for i in range(1,K)), 'primitive word')
        need(all(x.denominator == d for x in z['x']), 'common exact denominator')
        need(gcd(d,z['D']) == 1 and z['M'] % d == 0, 'split conductor')
        need(all(s.denominator == 1 for s in z['S']), 'S integral')
        need(all(u.denominator == d for u in z['U']), 'U exact denominator d')
        need(len(set(z['H']))>1 and min(z['x'])>=1, 'R1 and R4')
        need(all(abs(u)>=(2 if h==0 else 1) for u,h in zip(z['U'],z['H'])), 'R5')
        cross = [i for i in range(t) if z['U'][i]*z['U'][i+1]<0]
        need(len(cross)%2==1, 'R8')
        need(all(3*abs(z['U'][i])+1<2**z['H'][i]
                 and z['alpha'][i]<z['H'][i] for i in cross), 'R6 and R7')
        entries.append(dict(d=d,t=t,a=z['a'],word=w))
    need(len(entries) == 19, 'complete nineteen-word input domain')
    cells = [half_cell(t,a) for t,a in sorted({(z['t'],z['a']) for z in entries})]
    need(all(not z['hits'] for z in cells), 'all control half cells empty')
    need([(z['t'],z['a'],z['B']) for z in cells] == [
        (6,10,6),(9,15,6),(11,18,10),(13,21,16),(18,30,6),(21,35,6),
        (22,35,81),(24,39,12),(29,46,387),(32,53,7),(36,58,19),(41,65,1193)],
        'complete twelve-cell exact minimum bounds')
    # Small independent composition calibration of the min-bound checker.
    for z in cells:
        if z['t']<=11:
            hits=[w for w in compositions(z['a'],z['t']) if rho(w)%(2**z['a']-3**z['t']) == 0]
            need(not hits, 'small exhaustive word calibration')
    for t in (1,2,3,5):
        need(half_cell(t,2*t)['hits'] == [(1,[2]*t)], 'trivial positive calibration')
    # Small R1-R8 witness and successful ordinary, changed-forcing repair.
    w1753 = next(z['word'] for z in entries if z['d']==1753 and z['t']==6)
    w47 = (1,1,1,1,2,1,2,1,3,2,1,2,5,1,1,3)
    w47 = w47[4:]+w47[:4]
    w103427 = (1,1,1,1,3,1,3,2,1,1,1,4)
    w2617 = (3,1,1,2,1,2,1,3,2,3,1,3,1,1,1,1,2,1)
    w5063 = (1,1,1,1,1,5,1,1,1,3,1,1,2,4)
    need(all(w5063 != w5063[i:]+w5063[:i] for i in range(1,len(w5063))),
         'primitive negative-carry control')
    need(all(x.denominator == 1 for x in cycle(w5063,5063)),
         'ordinary negative-carry source')
    data = dict(controls=len(entries),cells=cells,
                control1753=carry_table(w1753), forcing47=carry_table(w47,47),
                forcing103427=carry_table(w103427,103427),
                forcing2617=carry_table(w2617,2617),
                forcing5063=carry_table(w5063,5063))
    need(len(data['forcing5063']['good']) == 1, 'unique integral strip lift')
    sole=data['forcing5063']['good'][0]
    need(sole['q'] == (1,1,1,0,0,0,1), 'negative-carry unique lift')
    need(sole['k'] == ['719','-1453','-2304','-1728','-2592','-3888','-1043'],
         'nonnegative-carry obstruction')
    z = profile(w5063, 5063)
    weights, A = [], 0
    for i, e in enumerate(z['alpha'][:7]):
        weights.append(3**(6-i)*2**A)
        A += e
    triples = ((0,0,0),(0,0,1),(0,1,1),(1,1,1))
    left = [sum(c*2**q for c,q in zip(weights[:3],qs)) % 23 for qs in triples]
    right = [sum(c*2**q for c,q in zip(weights[3:6],qs)) % 23 for qs in triples]
    last = [weights[6]*2**q % 23 for q in range(3)]
    need(weights == [729,486,324,432,288,192,512]
         and (left,right,last) == ([21,0,3,19],[15,0,12,7],[6,12,1]),
         'exposed block-residue proof table')
    need([(i,j,k) for i in range(4) for j in range(4) for k in range(3)
          if (left[i]+right[j]+last[k]) % 23 == 0] == [(3,0,1)],
         'unique residue-table solution')
    need(gcd(5063,z['D']) == 83
         and sum(c*2**q for c,q in zip(weights,sole['q'])) == 5014,
         'reduced modulus and target numerator')
    (HERE/'output').mkdir(exist_ok=True)
    (HERE/'output/carry_checks.json').write_text(json.dumps(data,indent=2)+'\n')
    print('exact near-source replays:', len(entries))
    print('half-cell exclusions (t,a,B):', [(z['t'],z['a'],z['B']) for z in cells])
    expected = {'control1753': (79,69,0,0,0,0),
                'forcing47': (312,312,7,3,7,2),
                'forcing103427': (24,24,6,0,4,0),
                'forcing2617': (132,132,16,3,12,0),
                'forcing5063': (48,46,1,0,0,0)}
    for label in expected:
        z=data[label]
        shaved=[r for r in z['good'] if all(q<max(1,H) for q,H in zip(r['q'],z['H']))]
        need((z['lifts'],z['words'],len(z['good']),
              sum(r['nonnegative_forcing'] for r in z['good']),
              sum(r['nonnegative'] for r in z['good']),len(shaved)) == expected[label],
             'complete retained carry counts: '+label)
        print(label, 'lifts',z['lifts'],'words',z['words'],'integral target lifts',len(z['good']),
              'shaved',len(shaved),'nonnegative forcing',sum(r['nonnegative_forcing'] for r in z['good']))
    print('Near-source and carry checks complete; no universal selector certified')
