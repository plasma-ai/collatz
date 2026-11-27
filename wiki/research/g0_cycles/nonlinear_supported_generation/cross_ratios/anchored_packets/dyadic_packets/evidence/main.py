"""Exact evidence for dyadic packets and bounded changed-clock exclusion.

From the repository root:
  uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence/main.py

Checks the two literal ordinary windows, full affine matching, exact maximum
certificates, support failures, retained controls, a primitive doubled native
cycle, the bounded-half rational obstruction, all changed-clock parameters
A+B<=40 and depths 1..3, and descent of every odd start below 25944094.
Inputs are embedded exact integers and words. Arithmetic is Python integers
and fractions. Default and --quick have identical coverage, normally under a
minute. No private files, cached successes or external verification heights
are used. This is author evidence, not a universal source-cover theorem.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
OUTPUT = Path(__file__).resolve().parent / "output"


def require(ok, label):
    if not CHECK.check(label, bool(ok)):
        raise ValueError(label)


def carry(word, q=3):
    c = a = 0
    for b in word:
        c = q*c + 2**a
        a += b
    return c


def rotations(word):
    return [word[i:]+word[:i] for i in range(len(word))]


def words(length, total):
    for cuts in combinations(range(1, total), length-1):
        ends = (0,)+cuts+(total,)
        yield tuple(ends[i+1]-ends[i] for i in range(length))


def step(x, q=3, d=1):
    y = q*x+d
    if y == 0:
        raise ValueError("zero has no finite valuation")
    a = (y & -y).bit_length()-1
    return y//2**a, a


def path(x, word, q=3, d=1):
    ans = [x]
    for a in word:
        x, actual = step(x, q, d)
        require(actual == a, "literal prescribed valuation")
        ans.append(x)
    return ans


def lines(word, p=F(1), c=F(0)):
    ans = [(p, c)]
    for a in word:
        p, c = 3*p/2**a, (3*c+1)/2**a
        ans.append((p, c))
    return ans


def primes(n):
    ans = set()
    p = 2
    while p*p <= n:
        if n % p == 0:
            ans.add(p)
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        ans.add(n)
    return ans


def to_one(x):
    ans = [x]
    while ans[-1] != 1:
        if len(ans) > 10000:
            raise ValueError("finite witness did not reach 1 within guard")
        ans.append(step(ans[-1])[0])
    return ans


def packets():
    specs = [
        ((1,1,1,2,3), (1,2,1,1,3), 5,4,1,4271,3,4,F(9,64)),
        ((1,1,1,1,1,1,5,2)*2,
         (1,1,1,2,1,1,2,1,1,2,1,2,2,1,3,4),
         5,8,-3,1050700159,6,11,F(1549707,65536)),
    ]
    records = []
    for u,v,p,Q,s,x,i,j,margin in specs:
        require((len(u),sum(u)) == (len(v),sum(v)), "same full clock")
        d = 2**sum(u)-3**len(u)
        require(Q*carry(v) == p*carry(u)+s*d, "full carry matching")
        src = lines(u)
        tar = lines(v,F(p,Q),F(s,Q))
        require(tar[-1] == (p*src[-1][0]/Q,(p*src[-1][1]+s)/Q),
                "variable-input endpoint identity")
        a,b = tar[j]
        require(all(a >= c and 5*(a-c)+b-e >= 0 for c,e in tar),
                "one target line is maximal on x>=5")
        c,e = src[i]
        require(c >= a and 5*(c-a)+e-b == margin and margin > 0,
                "source state exceeds entire target envelope")
        require((p*x+s) % Q == 0, "ordinary integral entry")
        xs = path(x,u)
        zs = path((p*x+s)//Q,v)
        require(Q*zs[-1] == p*xs[-1]+s, "ordinary matched endpoint")
        require(min(xs) >= 5 and min(zs) > 1 and max(zs) < max(xs),
                "positive nontrivial ordinary window and smaller maximum")
        complete = to_one(x)
        paid = set().union(*(primes(n) for n in complete))
        missing = set().union(*(primes(n) for n in zs))-paid
        records.append(dict(source_word=u,target_word=v,source=xs,target=zs,
                            source_max=max(xs),target_max=max(zs),
                            margin=str(margin),unpaid=sorted(missing)))
    require(records[0]["source"] == [4271,6407,9611,14417,10813,4055],
            "first ordinary source witness")
    require(records[0]["target"] == [5339,8009,6007,9011,13517,5069],
            "first ordinary target witness")
    require(records[0]["unpaid"] == [19,37,281,1931,6007,8009,9011],
            "first full-path support failure")
    require((records[1]["source_max"],records[1]["target_max"]) ==
            (11968131509,7100234273), "doubled ordinary maximum witness")
    require(656687599 in records[1]["unpaid"] and
            primes(656687599) == {656687599}, "doubled unpaid entry prime")
    w = specs[1][0][:8]
    v = specs[1][1]
    d,e = 2**13-3**8,2**13+3**8
    require((carry(w),carry(v),d,e) == (8225,66816337,1631,14753),
            "doubled exact carries and conductors")
    require(8*carry(v) == e*(5*carry(w)-3*d), "whole doubled factor payment")
    require(v.count(4) == 1, "unique exponent 4 certifies primitive period 16")
    vr = v[7:]+v[:7]
    require(sum(vr[:8]) == sum(vr[8:]) == 13 and
            (carry(vr[:8]),carry(vr[8:])) == (10489,39995) and
            carry(vr[8:])-carry(vr[:8]) == 2*e,
            "balanced-half collision at the specified rotated phase")
    native = [carry(t)//e for t in rotations(v)]
    require(all(carry(t) % e == 0 for t in rotations(v)), "all phases pay E")
    require(path(native[0],v,d=d) == native+[native[0]], "literal native cycle")
    require((max(carry(t) for t in rotations(w)),max(native)) == (110635,71743),
            "native peak descent")
    require(carry(w) % d != 0, "displayed source word is not an ordinary cycle")
    modulus = 2**30
    residue = ((2**26*15-carry(w+w))*pow(3**16,-1,modulus)) % modulus
    require(residue == 1050700159, "ordinary residue with final odd boundary")
    q5_residual = 8*carry(v,5)-(2**13+5**8)*(5*carry(w,5)-3*(2**13-5**8))
    require(q5_residual == -301927725186, "identity is not multiplier-five")
    return records


def controls_and_rational_obstructions():
    cases = [(5,3,-1,(1,2)), (17,3,-1,(1,1,1,2,1,1,4)),
             (13,5,1,(1,1,5)), (17,5,1,(1,3,3)),
             (-5,3,1,(1,2)), (-17,3,1,(1,1,1,2,1,1,4)),
             (-1,3,1,(1,)), (1,3,1,(2,))]
    packet = (1,1,1,1,1,1,5,2)*2
    for x,q,d,w in cases:
        require(path(x,w,q,d)[-1] == x, "retained control closes literally")
        require(not any(tuple(w[(i+k) % len(w)] for k in range(16)) == packet
                        for i in range(len(w))), "control lacks doubled packet")
    w = (1,1,2,2,2)
    cs = [carry(v) for v in rotations(w)]
    require(cs == [283,431,653,493,373], "uncovered rational source carries")
    pool = {carry(v) for v in words(5,8)}
    require(len(pool) == 35, "whole carry class enumerated")
    require(not any((c+s*13) % 2**j == 0 and (c+s*13)//2**j in pool
                    for c in cs for j in (1,2,3)
                    for s in range(1-2**j,2**j,2)), "no bounded one-tour half match")
    modulus = 2**20*3**6
    scale = pow(13,-1,modulus)
    d = 13*scale
    ns = [scale*c for c in cs]
    require((modulus,scale,d) == (764411904,588009157,7644119041),
            "finite-modulus native witness")
    require(path(ns[0],w,d=d) == ns+[ns[0]], "native witness literal closure")
    require(all(step(ns[i])[1] == a and
                (3*ns[i]+1-2**a*ns[(i+1) % len(w)]) % modulus == 0
                for i,a in enumerate(w)), "ordinary local valuations and congruences")
    require(3*ns[0]+1-2*ns[1] == -7644119040, "literal ordinary edge fails")
    v = (1,1,1,1,1,1,2,5,1,1,1,4)
    ns = path(601,v,d=295)
    require(ns == [601,1049,1721,2729,4241,6509,9911,7507,713,1217,1973,3107,601],
            "primitive doubled native witness")
    require(len(set(ns[:-1])) == 12 and carry(v) % 1753 == 0,
            "extra conductor cancellation need not repeat the base period")


def changed_clock_bounds():
    def extrema(length,total):
        return 3**length-2**length, (1+2**(total-length+1))*3**(length-1)-2**total
    expected = [F(138779331509,21459),F(278097652541,21459),F(556734294605,21459)]
    records = []
    for j,exact in enumerate(expected,1):
        Q = 2**j
        best = F(0)
        count = 0
        pin = None
        for A in range(1,40):
            for B in range(1,41-A):
                for l in range(1,A+1):
                    cm,cM = extrema(l,A)
                    for h in range(1,B+1):
                        E = 2**A*3**h-2**B*3**l
                        if not E:
                            continue
                        count += 1
                        vm,vM = extrema(h,B)
                        fmax = max(abs(2**B*cm-Q*2**A*vM),
                                   abs(2**B*cM-Q*2**A*vm))
                        fmax += (Q-1)*(2**(A+B)+2**A*3**h)
                        bound = F(fmax,abs(E))
                        if bound > best:
                            best,pin = bound,(l,A,h,B)
        require(count == 111720 and best == exact and pin == (1,10,13,29),
                "complete changed-clock extrema and maximizing parameter")
        records.append(str(best))
    require(expected[-1] < 25944094, "uniform strict height ceiling")
    return records


def finite_basin():
    limit = 25944094
    total = count = 0
    longest = (0,1)
    peak = (1,1)
    for n in range(3,limit,2):
        x = n
        steps = 0
        while x >= n:
            y = 3*x+1
            x = y >> ((y & -y).bit_length()-1)
            steps += 1
            if steps > 10000:
                raise ValueError(("initial descent guard exhausted",n,x))
            if x > peak[0]:
                peak = (x,n)
        count += 1
        total += steps
        if steps > longest[0]:
            longest = (steps,n)
    require((count,total,longest,peak) ==
            (12972046,45295329,(184,20638335),(102098975067917,19638399)),
            "every odd start in the exact interval descends below itself")
    return dict(starts=count,steps=total,longest=longest,peak=peak)


def main():
    evidence_parser(__doc__).parse_args()
    data = dict(packets=packets())
    controls_and_rational_obstructions()
    data["changed_clock_bounds"] = changed_clock_bounds()
    data["basin"] = finite_basin()
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT/"results.json").write_text(json.dumps(data,indent=2)+"\n")
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())
