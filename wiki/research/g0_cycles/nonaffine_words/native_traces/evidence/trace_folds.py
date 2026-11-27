# evidence: entry
"""Cyclic barycentre, three-term repair, and larger finite half-source tests.

uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/trace_folds.py

Uses standard-library exact integers/Fractions, tools.Checker and the owner's
arithmetic helper. Full and --quick have the same coverage, normally under a
minute and below 1 GiB. Checks every invariant-mass primitive necklace in ten
specified cells; direct and failed trace examples; the prime-44835377399
positive-pair obstruction; and source-derived pair descents for 5313 generated
half sources in ten specified cells. It does not assert uniform termination,
ordinary source coverage, or an explicitly computed least-maximum prime cycle.
"""

import itertools
import sys
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from arithmetic import carry, conductor, follow, halves, literal, need, oddpart, step


def weights(word, r):
    k, a = len(word), sum(word)
    need(r >= 2 and k % r == a % r == 0, 'proper integral block counts')
    t, b = k//r, a//r
    result = []
    for i in range(k):
        rotated = (word+word)[i:i+k]
        offsets = [sum(rotated[:j*t])-j*b for j in range(r)]
        low = min(offsets)
        coeffs = [1 << (v-low) for v in offsets]
        mass = sum(coeffs)
        power = (mass & -mass).bit_length()-1
        result.append((coeffs, mass, mass >> power, low+power))
    return t, b, result


def check_fold(word, r, d=None):
    t, b, rows = weights(word, r)
    if len({row[2] for row in rows}) != 1:
        return None
    q = conductor(word)
    d = q if d is None else d
    xs = literal(word, d)
    k = len(word)
    ys = [Fraction(sum(c*xs[(i+j*t) % k] for j,c in enumerate(row[0])), row[1])
          for i,row in enumerate(rows)]
    f = [word[i]+rows[(i+1) % k][3]-rows[i][3] for i in range(k)]
    mass = rows[0][2]
    det = 2**b-3**t
    need(det > 0 and all(e >= 1 for e in f), 'positive density and target exponents')
    need(all(ys[i] == ys[(i+t) % k] and f[i] == f[(i+t) % k] for i in range(k)), 'actual folded rows repeat in t')
    need(sum(f[:t]) == b, 'exact folded clock')
    need(all(2**f[i]*ys[(i+1) % k] == 3*ys[i]+d for i in range(k)), 'literal affine unit-forcing rows')
    need(all(gcd(mass,det) % y.denominator == 0 for y in ys), 'full denominator intersection')
    target_q = det//gcd(det,carry(f[:t]))
    need(gcd(det,q*mass) % target_q == 0, 'unit-forcing conductor bound')
    B = sum((Fraction(3**(j*t),2**(j*b)) for j in range(r)), Fraction())
    for i,row in enumerate(rows):
        rotated = (word+word)[i:i+k]
        V = sum((Fraction(carry(rotated[:j*t]),2**(j*b)) for j in range(r)), Fraction())
        raw_mass = Fraction(mass*2**max(row[3],0),2**max(-row[3],0))
        need((raw_mass*ys[i]-d*V)/B == xs[i], 'decorated inverse at every source phase')
    if gcd(mass,det) == 1:
        need(all(y.denominator == 1 and y.numerator % 2 for y in ys), 'entire integer odd target')
        for i,e in enumerate(f):
            nxt, val = step(ys[i].numerator,d)
            need((nxt,val) == (ys[(i+1) % k].numerator,e), 'exact target valuation')
    return mass, f[:t], ys[0]


def compositions(k, a):
    for cuts in itertools.combinations(range(1,a),k-1):
        ends = (0,)+cuts+(a,)
        yield [ends[i+1]-ends[i] for i in range(k)]


def mass_examples():
    cases = [(2,2,4,8,3),(2,3,5,20,4),(2,4,7,212,16),
             (3,2,4,75,14),(3,3,5,333,22),(3,4,7,13995,138),
             (4,2,4,800,85),(4,3,5,6288,130),(5,2,4,9225,548),
             (3,5,8,54477,208)]
    for r,t,b,n_expected,f_expected in cases:
        n_total = n_fold = 0
        for w in compositions(r*t,r*b):
            k = len(w)
            if any(w == w[:s]*(k//s) for s in range(1,k) if k % s == 0):
                continue
            if tuple(w) != min(tuple(w[i:]+w[:i]) for i in range(k)):
                continue
            n_total += 1
            out = check_fold(w,r)
            if out is not None:
                n_fold += 1
                if r == 2:
                    need(not halves(w), 'equal-half rigidity')
        need((n_total,n_fold) == (n_expected,f_expected), 'specified complete finite mass test')
    w = [1,1,1,1,3]+[1,1,1,1,4]+[1,1,1,1,5]
    need(check_fold(w,3) == (1,[1,1,1,1,4],Fraction(39413323)), 'direct 15-to-5 supplied fold')
    xs = literal(w,2428309)
    need((min(xs),max(xs)) == (25936331,279399689), 'direct fold source extrema')
    need(conductor([1,1,1,1,4]) == 13, 'direct fold full prime cancellation')
    need(check_fold([1,1,1,1,1,5],2,59) == (5,[1,1,3],Fraction(1121,5)), 'coprimality omission counterexample')


def traces(word, r, d):
    xs = literal(word,d)
    t, b, rows = weights(word,r)
    seeds = []
    for i,row in enumerate(rows):
        s = sum(c*xs[(i+j*t) % len(xs)] for j,c in enumerate(row[0]))
        seeds.append(oddpart(s))
        block_carry = sum(c*carry((word+word)[i+j*t:i+(j+1)*t])
                          for j,c in enumerate(row[0]))
        # This is the exact cyclic trace identity, at every reanchoring.
        need((2**b-3**t)*s == d*block_carry, 'full cyclotomic trace identity')
        need((2**b-3**t) % (d//gcd(d,oddpart(s))) == 0, 'trace seed conductor divides shorter determinant')
    return xs, rows, seeds


def trace_repairs():
    q, p = 2428309, 186793
    original = [1]*12+[2,3,7]
    terminal = [1,1,2,1,2,1,3,1,2,1,2,1,1,4,1]
    x0, _, s0 = traces(original,3,q)
    xt, rt, st = traces(terminal,3,q)
    need(s0[4] == oddpart(8*x0[4]+x0[9]+x0[14]) == 481739147, 'original bounded ternary seed')
    need(s0[4] < max(x0) and q//gcd(q,s0[4]) == 13, 'original full conductor reduction')
    z = follow(s0[4],q)
    need((z['transient'],z['K'],z['M']) == (13,15,346127429), 'original maximum descent')
    need(st[0] == oddpart(2*xt[0]+xt[5]+xt[10]) == 146632505 < max(xt), 'terminal bounded ternary seed')
    z = follow(st[0],q)
    need((z['transient'],z['K'],z['anchor']) == (11,1,p), 'terminal period descent with reduced conductor 13')
    need([v[2] for v in rt[:5]] == [1,5,1,5,7], 'failure of invariant odd mass')
    y0 = Fraction(sum(c*xt[j*5] for j,c in enumerate(rt[0][0])),rt[0][1])
    y1 = Fraction(sum(c*xt[1+j*5] for j,c in enumerate(rt[1][0])),rt[1][1])
    need((y0,y1,(3*y0+q)/y1) == (Fraction(146632505,2),Fraction(444754133,5),Fraction(5,2)), 'non-dyadic literal row obstruction')
    w = [1,1,1,3,1,1,1,1,1,2,1,2,1,2,5]
    xs, _, seeds = traces(w,3,13)
    need((min(xs),max(xs)) == (131,1853) and min(xs)>3*13, 'native trace-failure source size')
    need(sorted(set(seeds)) == [2135,3235,3745,4937,5663], 'all five canonical three-block seeds')
    for seed in set(seeds):
        target = follow(seed,13)
        need((target['K'],target['M']) == (15,1853), 'every canonical trace closes at the original rank')
    for seed, transient in ((oddpart(xs[0]+xs[1]),6),
                            (oddpart(2*xs[0]+xs[1]+xs[4]),10)):
        target = follow(seed,13)
        need((target['transient'],target['K'],target['anchor']) == (transient,1,1), 'literal repair outside canonical trace seeds')
    # Required controls retain their original primitive counts. Repeating
    # their presentation must not make a proper block divisor available.
    for n,m,d,k in ((5,3,-1,2),(17,3,-1,7),(-5,3,1,2),(-17,3,1,7),
                    (13,5,1,3),(17,5,1,3)):
        x, word = n, []
        for _ in range(k):
            x,e = step(x,d,m); word.append(e)
        need(x == n and gcd(k,sum(word)) == 1, 'original control counts do not enter block-fold domain')


def prime_pair_control():
    p, n, ell = 44835377399, 22417688699, 19137051330
    need(all(p % j for j in range(2,isqrt(p)+1)), 'prime-control primality')
    need(n % 2 and pow(2,n,p) == 1 and pow(2,ell,p) == 3, 'common odd-order dyadic subgroup')
    hits = [(k,a) for k in range(1,42) for a in range(1,36*k)
            if pow(2,a,p) == pow(3,k,p)]
    need(p+3 < 2**36 and hits == [(41,65)], 'entire native conductor-p clock range through period 41')
    w = [int(c) for c in '21121312122121113211222111312122113121212']
    xs = literal(w,p)
    need((len(w),sum(w),conductor(w)) == (41,65,p), 'nonempty native period-41 class')
    need((min(xs),max(xs)) == (34474364567693,131095911613483), 'retained native source')
    need(gcd(41,65) == 1 and 9*2**65 < 10*3**41, 'no proper block divisor and every such minimum exceeds 3p')
    # No enumeration of a least-maximum cycle is claimed. Well-ordering of
    # the nonempty finite 41/65 word class supplies that minimal hard instance.


def collision_sources(t,b):
    dh, ep = 2**b-3**t, 2**b+3**t
    bins, seen = {}, set()
    for v in compositions(t,b):
        cv = carry(v)
        bucket = bins.setdefault(cv % ep, [])
        for cu,u in bucket:
            d = dh//gcd(dh,cu+cv)
            w = u+v
            k = len(w)
            if any(w == w[:s]*(k//s) for s in range(1,k) if k % s == 0):
                continue
            xs = literal(w,d)
            if min(xs) < 3*d:
                continue
            phase = xs.index(min(xs))
            w = w[phase:]+w[:phase]
            key = d,tuple(w)
            if key in seen:
                continue
            seen.add(key)
            need(conductor(w) == d and any(h['plus'] for h in halves(w)), 'generated native plus-linked source')
            yield d,w,xs[phase:]+xs[:phase]
        bucket.append((cv,v))


def larger_pair_supplies():
    cells = [(8,13),(9,15),(10,16),(10,17),(11,18),(12,20),
             (13,21),(13,22),(14,23),(15,24)]
    total = 0
    for t,b in cells:
        for d,w,xs in collision_sources(t,b):
            total += 1
            seeds = sorted({oddpart(x+y) for i,x in enumerate(xs) for y in xs[i+1:]})
            found = False
            for seed in seeds:
                try:
                    target = follow(seed,d)
                except ValueError:
                    # An unresolved seed is not evidence of closure. A source
                    # passes only after a different literal witness is found.
                    continue
                if target['anchor'] != d and (target['K'],target['M']) < (len(w),max(xs)):
                    need(conductor(target['word']) == d//gcd(d,seed), 'whole target conductor')
                    need(literal(target['word'],d), 'entire primitive target word')
                    found = True
                    break
            need(found, 'literal lower-rank pair witness for every generated source')
    need(total == 5313, 'specified larger finite family size')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for check in (mass_examples,trace_repairs,prime_pair_control,larger_pair_supplies):
        try:
            check()
        except (ArithmeticError,ValueError,KeyError,TypeError) as error:
            checker.check(check.__name__,False,str(error))
        else:
            checker.check(check.__name__,True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
