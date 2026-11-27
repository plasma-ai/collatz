"""Exact packet, control, subset, grouping, and positional-sharpness checks."""

from fractions import Fraction
from math import gcd, log2

from .core import formal, require


def val2(n):
    require(n != 0, "valuation at zero")
    n = abs(n)
    return (n & -n).bit_length() - 1


def packet(d, gap, dn, p=3, sign=1):
    # Apply the clock branches to zero with an unreduced denominator 2^t.
    toll = 0
    odd = 0
    for t, bit in enumerate(gap):
        if bit:
            toll *= p
            odd += 1
        else:
            toll += sign * (1 << t)
    require(gap[0] == 0 and gap[-1] == 0, "packet must join anchors")
    require(toll % 2 != 0, "packet toll must be odd")
    return dict(d=d, dn=dn, G=len(gap), o=odd,
                a=d+odd, b=len(gap)+dn, toll=toll, gap=gap)


def compose(rows, p=3):
    A = B = E = 0
    prefixes = [(A, B, E)]
    for r in rows:
        E = p**r['a'] * E + (1 << B) * r['toll']
        A += r['a']
        B += r['b']
        prefixes.append((A, B, E))
    return prefixes


def least_bank(rows, p=3, sign=1):
    A, B, E = compose(rows, p)[-1]
    # Fix oddness at the terminal bank as well as the completed rows.
    modulus = 1 << (B + 1)
    r = (((1 << B) - E) * pow(p**A, -1, modulus)) % modulus
    if p > 3:
        kappa = p - 2
        state = sign * pow(2, -rows[0]['d'], kappa) % kappa
        r += modulus * ((state-r) * pow(modulus, -1, kappa) % kappa)
    return r if r > 0 else modulus * (p-2)


def realize(rows, M, p=3, sign=1):
    kappa = p-2
    z = (1 << rows[0]['d']) * M
    require((z-sign) % kappa == 0, "state congruence")
    x = (z-sign)//kappa
    banks = [M]
    for r in rows:
        require(val2(kappa*x+sign) == r['d'], "source depth")
        word = [1]*r['d'] + r['gap']
        for bit in word:
            require(x > 0 and x % 2 == bit, "parity or positivity")
            x = (p*x+sign)//2 if bit else x//2
        require(val2(kappa*x+sign) == r['dn'], "target depth")
        banks.append((kappa*x+sign) >> r['dn'])
        require((1 << r['b'])*banks[-1] ==
                p**r['a']*banks[-2]+r['toll'], "packet identity")
        require(gcd(banks[-2], banks[-1]) <= abs(r['toll']), "gcd bound")
        require(r['toll'] % gcd(banks[-2],banks[-1]) == 0, "gcd divisibility")
    return banks


def positive_subsets(rows, M, banks):
    prefixes = compose(rows)
    A, B, E = prefixes[-1]
    terms = [3**A*M]
    for j,r in enumerate(rows):
        Aj1 = prefixes[j+1][0]
        Bj = prefixes[j][1]
        terms.append(3**(A-Aj1) * (1 << Bj) * r['toll'])
    require(all(t > 0 for t in terms), "positive terms")
    require(sum(terms) == (1 << B)*banks[-1], "expanded row")
    checks = 0
    for mask in range(1, (1 << len(terms))-1):
        total = sum(t for j,t in enumerate(terms) if mask >> j & 1)
        if mask & 1:
            missing = next(j for j in range(len(rows)) if not (mask >> (j+1) & 1))
            predicted = prefixes[missing][1]
        else:
            first = next(j for j in range(len(rows)) if mask >> (j+1) & 1)
            predicted = prefixes[first][1]
        require(val2(total) == predicted, "first-missing valuation formula")
        require(val2(total) < B, "proper subsum has full precision")
        checks += 1
    return checks


def amortization(rows, M, banks):
    # epsilon=0 suffices for the exact lost joining-bank product.
    B = sum(r['b'] for r in rows)
    tauprod = 1
    local = Fraction(1)
    joinprod = 1
    for i,r in enumerate(rows):
        tauprod *= r['toll']
        local *= Fraction(1 << r['b'], banks[i]*r['toll'])
        if i:
            joinprod *= banks[i]
    global_ratio = Fraction(1 << B, M*tauprod)
    require(global_ratio == local*joinprod, "joining-bank price")
    return sum(log2(m) for m in banks[1:-1])


def tape_rows(name, n):
    tape = formal(name, n+1)
    return [packet(tape[i][0], [0]*tape[i][1], tape[i+1][0]) for i in range(n)]


def grouping_profile(rows):
    n = len(rows)
    # Maximize sum of retained group surpluses by exact rational DP.
    # All partitions into a given number of groups are searched.
    carries = {}
    for left in range(n):
        for right, (_, _, E) in enumerate(compose(rows[left:])[1:], left+1):
            carries[left,right] = E
    previous = {0: (1, [])}
    results = []
    total_B = sum(r['b'] for r in rows)
    total_depth = sum(r['dn'] for r in rows)
    for k in range(1, min(n, 8)+1):
        current = {}
        for right in range(k,n+1):
            candidates = [(cost*carries[left,right], cuts+[right])
                          for left,(cost,cuts) in previous.items() if left < right]
            current[right] = min(candidates)
        cost, cuts = current[n]
        results.append(dict(groups=k, cuts=cuts,
                            retained_surplus=round(total_B-log2(cost),6),
                            surplus_per_depth=round((total_B-log2(cost))/total_depth,6)))
        previous=current
    return results


def near_extreme_gap(D):
    # Q=3D-2G grows as sqrt(D), all interior peaks strictly below next peak.
    Qtarget = max(12, int(D**0.5)*2)
    G = (3*D-Qtarget)//2
    Q = 3*D-2*G
    word = [0]
    runs = []
    while len(word)<G:
        j = len(word)
        hmax = (Q+2*j-1)//3
        h = min(hmax, G-j-1)
        if h > 0:
            runs.append((j,h))
            word += [1]*h
        word.append(0)
    require(len(word)==G, "gap length")
    for j,h in runs:
        require(3*h-2*j < Q, "interior anchor not dominated")
    return word,Q,runs


def sharpness():
    data=[]
    for D in (32,128,512,2048,8192,32768):
        gap,Q,runs=near_extreme_gap(D)
        r=packet(D,gap,D+1)
        # Actual domination target uses D+1; constructed bound for D is stronger.
        tau=r['toll']
        G=len(gap)
        require(tau > 0, "positive toll")
        # Exact generic estimate, no floating comparisons in proof assertions.
        require(tau * (1 << r['o']) <= (1 << G)*3**r['o'], "toll upper bound")
        # From first even source alone: tau >= 3^o (the first time weight is 1).
        require(tau >= 3**r['o'], "first-source lower bound")
        data.append(dict(D=D, next_depth=D+1, G=G, Q=Q+3,
                         zeros=gap.count(0), interior_runs=len(runs),
                         surplus_per_depth=(r['b']-log2(tau))/(D+1)))
    return data


def controls():
    out=[]
    for p,sign,d,g,M in ((3,1,1,1,1),(3,-1,2,1,1),
                        (5,1,2,3,1),(5,1,3,4,5)):
        rows=[packet(d,[0]*g,d,p,sign) for _ in range(12)]
        banks=realize(rows,M,p,sign)
        for A,B,E in compose(rows,p)[1:]:
            require((p**A*M+E) % (1 << B) == 0, "control prefix divisibility")
            require((-E*pow(p**A,-1,1 << B)) % (1 << B) == M % (1 << B),
                    "control stable dyadic residue")
        require(all(m==M for m in banks), "cycle banks constant")
        out.append(dict(p=p,sign=sign,d=d,g=g,M=M))
    return out


def run():
    out={"controls":controls(), "subsets":[], "grouping":{},
         "sharpness":sharpness()}
    for name in ('h3','tm_ramp','irregular'):
        rows=tape_rows(name,10)
        M=least_bank(rows)
        banks=realize(rows,M)
        checks=positive_subsets(rows,M,banks)
        price=amortization(rows,M,banks)
        out['subsets'].append(dict(word=name,bank_bits=M.bit_length(),
                                  proper_subsets=checks,join_price_bits=price))
        out['grouping'][name]={}
        for n in (24,48,96):
            out['grouping'][name][n]=grouping_profile(tape_rows(name,n))
    return out
