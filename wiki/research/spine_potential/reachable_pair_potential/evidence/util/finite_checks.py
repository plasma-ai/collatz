"""Exact finite identities and explicitly exploratory diagnostics.

There is no claim of asymptotic coverage. Exact checks raise on failure, including with -O.
"""

from fractions import Fraction as F
from math import log2, sqrt
from decimal import Decimal, localcontext
import json


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def step(x, a=3, b=1):
    return (a*x+b)//2 if x % 2 else x//2


def coefficient(x, a=3):
    return F(a if x % 2 else 1, 2)


def core():
    states = [(y, y, F(1)) for y in range(1, 201)]
    for m in range(26):
        s, mu = {}, {}
        for _, x, c in states:
            s[x] = s.get(x, F(0)) + c/x
            mu[x] = mu.get(x, F(0)) + (c/x)**2
        pi = sum(v*v for v in s.values())
        h = sum(mu.values())
        nxt = [(y, step(x), c*coefficient(x)) for y, x, c in states]
        s1, mu1 = {}, {}
        for _, x, c in nxt:
            s1[x] = s1.get(x, F(0)) + c/x
            mu1[x] = mu1.get(x, F(0)) + (c/x)**2
        gain = sum(2*F(3*u, 3*u+1)*v*s.get(3*u+1, 0)
                   for u, v in s.items() if u % 2)
        loss = sum((1-F(3*u, 3*u+1)**2)*v*v
                   for u, v in s.items() if u % 2)
        tloss = sum((1-F(3*u, 3*u+1)**2)*v
                    for u, v in mu.items() if u % 2)
        require(sum(v*v for v in s1.values())-pi == gain-loss, 'pair energy')
        require(h-sum(mu1.values()) == tloss, 'trace loss')
        states = nxt
    x, product = 5, F(1)
    for _ in range(3):
        nxt = step(x, 3, -1)
        product *= (coefficient(x)*x/nxt)**2
        x = nxt
    require(x == 5 and product == F(81, 64), 'minus cycle')
    five_diagonal = sum(F(1, 4)+(F(25, 4) if x % 5 == 3 else 0)
                        for x in range(1, 6))/5
    require(five_diagonal == F(3, 2), 'five Haar diagonal')
    for y in range(1, 201):
        x, c = y, F(1)
        for _ in range(30):
            require(c/x <= F(1, y), 'five positive trace source domination')
            nxt = step(x, 5, 1)
            require((coefficient(x, 5)*x/nxt)**2 <= 1, 'five trace loss')
            c *= coefficient(x, 5)
            x = nxt
    return {'pair_identity_source_cutoff': 200, 'steps': 26,
            'minus_cycle_mass_factor': str(product),
            'five_Haar_diagonal': str(five_diagonal),
            'five_trace_substochastic_checked': True}


def forward_survivors(k):
    out = []
    for r in range(1, 2**k+1):
        x, c, good = r, F(1), True
        for _ in range(k):
            c *= coefficient(x)
            x = step(x)
            good = good and c >= 1
        if good:
            out.append(r % 2**k)
    return out


def clock_table(m):
    # Independent inverse word enumeration, complete incoming conductors.
    rows = [(0, 0)]
    out = [F(1) for _ in range(3**m)]
    for d in range(1, m+1):
        rows = [(p, b) for p, b in rows] + [(p+1, 3*b+2**(d-1)) for p, b in rows]
        for p, b in rows:
            c = F(3**p, 2**d)
            if c <= 1:
                continue
            modulus = 3**p
            r = b*pow(2**d, -1, modulus) % modulus
            for x in range(r, 3**m, modulus):
                out[x] = max(out[x], c)
    return out


def joint_test():
    rows = []
    for s in (10, 12, 14, 16, 18, 20):
        a, m = s//2, max(1, int(s/(2*log2(3))))
        fs = set(forward_survivors(a))
        cs = clock_table(m)
        # c >= (3/2)^(m/2), compared by squaring rational numbers.
        bs = {r for r, c in enumerate(cs) if c*c >= F(3, 2)**m}
        period = 2**a*3**m
        x0 = 2**s
        count = sum((x % 2**a in fs and x % 3**m in bs)
                    for x in range(x0, 2*x0))
        if s <= 12:
            complete = sum(x % 2**a in fs and x % 3**m in bs
                           for x in range(period))
            require(complete == len(fs)*len(bs), 'CRT product')
        rows.append({'scale': s, 'forward_bits': a, 'inverse_depth': m,
                     'joint_period': period, 'forward_classes': len(fs),
                     'backward_classes': len(bs), 'joint_count_on_shell': count,
                     'complete_period_product': len(fs)*len(bs)})
    records = []
    for n in (27, 703, 4095, 63728127):
        x, c, p, t, maximum = n, F(1), 0, 0, n
        best = None
        seen = set()
        while x not in seen:
            seen.add(x)
            if x >= maximum:
                maximum = x
                best = {'source': n, 'record': x, 'time': t, 'odd_count': p,
                        'conductor_exceeds_record': 3**p > x,
                        'conductor_to_record': float(F(3**p, x)),
                        'normalized_completion': float(x/c)}
            p += x % 2
            c *= coefficient(x)
            x = step(x)
            t += 1
            require(t < 10000, 'finite fixture completion limit')
        records.append(best)
    return {'CRT_census': rows, 'actual_record_conductors': records}


def q_three_halves(a):
    with localcontext() as ctx:
        ctx.prec = 60
        return (Decimal(1)+Decimal(a).sqrt())/(2*Decimal(2).sqrt())


def first_hit_potential(Y=512):
    # Full, completed orbits for this finite set of sources, no time truncation.
    # Each clock inequality is checked rationally before taking any powers.
    # Decimal values below are exploratory; the symbolic proof is separate.
    normalized = {}
    max_endpoint = 0
    edges = 0
    for y in range(1, Y+1):
        first = {}
        x, c, t = y, F(1), 0
        while x not in first:
            first[x] = c
            normalized[x] = normalized.get(x, 0.0) + float(c/x)**1.5
            max_endpoint = max(max_endpoint, x)
            c *= coefficient(x)
            x = step(x)
            t += 1
            require(t < 10000, 'finite fixture completion limit')
        for u, cu in first.items():
            require(first[step(u)] >= coefficient(u)*cu,
                    'first-hit clock must dominate transferred clock')
            edges += 1
    probes = [1, 2, 5, 8, 11, 19, 27, 41, 56, 82, 4616]
    vals = [{'x': x, 'f_lower_from_completed_sources': normalized.get(x, 0.0),
             'f_uniform_omitted_source_tail': 2/sqrt(Y)} for x in probes]
    # Fixed-depth Green profile equality at the noncyclic power-of-two witness.
    cutoff_witnesses = []
    for h in range(1, 5):
        b = 3**h
        endpoint, source = 2**b, (2**(b+1)-1)//3
        require(step(source) == endpoint, 'power-of-two predecessor')
        require(source % 3**h == endpoint % 3**h == 3**h-1,
                'same full depth-h conductor profile')
        # Phi_h = sqrt(x) / Gamma_h(x)^(1/3). Profiles cancel exactly.
        # (r(source)*Phi_h(Tsource)/Phi_h(source))^2 > 1.
        squared_ratio = F(3*source, 3*source+1)**4 * F(endpoint, source)
        require(squared_ratio > 1, 'finite Green cutoff Bellman failure')
        cutoff_witnesses.append({'depth': h, 'source': source, 'endpoint': endpoint,
                                'Bellman_ratio_squared': str(squared_ratio)})
    q3, q5 = q_three_halves(3), q_three_halves(5)
    require(q3 < 1 < q5, 'subcritical Haar control')
    return {'completed_sources': Y, 'rational_edge_checks': edges,
            'largest_endpoint': max_endpoint, 'samples': vals,
            'q_3': str(q3), 'q_5': str(q5), 'finite_Green_failures': cutoff_witnesses}


def corrections():
    # Dyadic doubling alone does not supply near-identity regularity.
    def h(x):
        return F(2)**((x//3).bit_length()-1)
    jump_x = 3*2**10-1
    require(h(2*jump_x) == 2*h(jump_x), 'doubling example')
    require(h(jump_x+1)/h(jump_x) == 2 > F(jump_x+1, jump_x),
            'local regularity counterexample')
    require(14**729 > 9**784 and 3*729 > 784,
            'positive coefficients in the run-length failure')
    maxima = {}
    for endpoint in (1, 2):
        clocks = []
        # Positive carry bounds every clock from y>endpoint by endpoint/y<1.
        for y in range(1, endpoint+1):
            x, c, seen = y, F(1), set()
            while x not in seen:
                if x == endpoint:
                    clocks.append(c)
                    break
                seen.add(x)
                c *= coefficient(x)
                x = step(x)
        maxima[endpoint] = max(clocks)
    require(maxima == {1: F(1), 2: F(3, 2)}, 'complete small inverse clocks')
    return {'doubling_without_local_regularity': [jump_x, jump_x+1],
            'kappa_over_x_at_1_2_1': ['1', '3/4', '1']}


if __name__ == '__main__':
    result = {'core': core(), 'corrections': corrections(),
              'two_sided': joint_test(), 'nonlocal_potential': first_hit_potential()}
    print(json.dumps(result, indent=2))
