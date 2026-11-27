"""Exact finite controls for spatial projection and fixed-anchor multipliers.

All identities are checked with rational coefficient dictionaries. The
golden-ratio outer-factor calculation is symbolic. No finite check proves
the uniform estimates left open in the accompanying argument.
"""
from collections import defaultdict
from fractions import Fraction as Q
import sympy as sp


def require(test, label):
    if not test:
        raise RuntimeError(label)


def tidy(poly):
    return {key: value for key, value in poly.items() if value != 0}


def add(*polys):
    result = defaultdict(Q)
    for poly in polys:
        for key, value in poly.items():
            result[key] += value
    return tidy(result)


def scale(poly, value):
    return tidy({key: value * coefficient for key, coefficient in poly.items()})


def mul(left, right):
    result = defaultdict(Q)
    for (t, m), value in left.items():
        for (j, k), coefficient in right.items():
            result[t+j, m+k] += value * coefficient
    return tidy(result)


def monomial(t, m, value=Q(1)):
    return {(t, m): value}


def positive(poly):
    return {key: value for key, value in poly.items() if key[1] >= 0}


def L(poly, a, c):
    result = defaultdict(Q)
    for (t, m), value in poly.items():
        result[t, (a*m+c)//2 if m % 2 else m//2] += value
    return tidy(result)


def back(poly, k):
    return {(t, m-k): value for (t, m), value in poly.items() if m >= k}


def lift(poly, a, r):
    return {(t, a*m+r): value for (t, m), value in poly.items()}


def branch(poly, parity):
    return {(t, (m-parity)//2): value for (t, m), value in poly.items()
            if m % 2 == parity}


def projector(poly, q):
    return {key: value for key, value in poly.items()
            if (key[1]+1) % (1 << q) == 0}


def trajectory(n, length, a=3, c=1):
    result = [n]
    for _ in range(length):
        n = (a*n+c)//2 if n % 2 else n//2
        result.append(n)
    return result


def energy(poly):
    return sum(abs(value)**2 for value in poly.values())


def run_checks():
    counts = defaultdict(int)
    # Each beta_k is a genuine, nonconstant polynomial in time.
    beta = {k: {(k % 3, 0): Q((-1)**k, k+1),
                (k % 3+2, 0): Q(1, 2*k+1)} for k in range(1, 13)}
    bminus = add(*(mul(value, monomial(0, -k)) for k, value in beta.items()))

    def B(poly):
        return positive(mul(bminus, poly))

    def branched_LB(poly, a, c):
        even, odd = branch(poly, 0), branch(poly, 1)
        r = (a+c)//2
        result = {}
        for k, value in beta.items():
            if k % 2 == 0:
                j = k//2
                term = add(back(even, j), lift(back(odd, j), a, r))
            else:
                j = (k-1)//2
                term = add(lift(back(even, j+1), a, r), back(odd, j))
            result = add(result, mul(value, term))
        return result

    for a, c in [(3, 1), (3, -1), (5, 1)]:
        for m in range(65):
            f = monomial(0, m)
            require(L(B(f), a, c) == branched_LB(f, a, c),
                    'parity-split backward-shift identity')
            counts['branch_formula'] += 1
            for q in range(1, 8):
                explicit = {}
                for k, value in beta.items():
                    if k <= m:
                        coefficient = (int((m-k+1) % (1 << q) == 0)
                                       - int((m+1) % (1 << q) == 0))
                        explicit = add(explicit, mul(value, monomial(0, m-k, Q(coefficient))))
                computed = add(projector(B(f), q), scale(B(projector(f, q)), -1))
                require(explicit == computed, 'full projector commutator')
                counts['projector_formula'] += 1

        # The extension preserves both Hardy halves, including the exponent zero.
        for m in range(-65, 66):
            f = monomial(0, m)
            require(positive(L(f, a, c)) == L(positive(f), a, c),
                    'Laurent transfer commutes with Hardy projection')
            counts['Laurent_projection'] += 1

    for a, c, n in [(3, 1, 3), (3, 1, 4), (3, 1, 21),
                     (3, 1, 27), (3, -1, 5), (5, 1, 7)]:
        for length in [2, 6, 10]:
            xs = trajectory(n, length, a, c)
            f = {(t, x): Q(1) for t, x in enumerate(xs[:-1])}
            leakage = B(f)
            left = add(leakage, scale(mul(monomial(1, 0), L(leakage, a, c)), -1))
            commutator = add(L(B(f), a, c), scale(B(L(f, a, c)), -1))
            right = add(B(monomial(0, n)),
                        scale(mul(monomial(length, 0), B(monomial(0, xs[-1]))), -1),
                        scale(mul(monomial(1, 0), commutator), -1))
            require(left == right, 'fixed source, terminal, and commutator')
            counts['source_identity'] += 1

    # The actual outer factor for the complete source 4, N=2.
    lam = (sp.Integer(3)-sp.sqrt(5))/2
    require(sp.simplify(lam**2-3*lam+1) == 0, 'outer factor algebra')
    s, u = sp.symbols('s u')
    # Divide out sqrt(lambda); only the first two negative modes can survive
    # the Hardy projection after multiplication by u^4+s*u^2.
    f = u**4+s*u**2
    b_relevant = 1-lam*s*u**-2+lam**2*s**2*u**-4
    projected = sum(term for term in sp.expand(b_relevant*f).as_ordered_terms()
                    if term.as_powers_dict().get(u, 0) >= 0)
    # A third term of b contributes to s^3 u^(-2), hence does not survive.
    expected = -lam*s*u**2-lam*(1-lam)*s**2
    require(sp.simplify(projected-f-expected) == 0, 'explicit nonzero projection error')
    leakage_squared = sp.simplify(lam**3 * (1+(1-lam)**2))
    require(sp.simplify(leakage_squared-lam**3*(1+lam)) == 0,
            'leakage norm formula')
    for t, m in [(1, 2), (2, 0)]:
        q = (2*t)//3+1
        require((m+1) % (1 << q) != 0, 'all pd projectors miss the leakage')
    # Exact complete orbit 4,2,1,2,... has d_t=0,0,1,0,1,... .
    for t, x in enumerate(trajectory(4, 40)):
        depth = ((x+1) & -(x+1)).bit_length()-1
        require(depth <= (2*t)//3, 'source 4 is a pd time')

    shifted_rows = []
    for length in [2, 3, 8, 31, 128]:
        f = {(t, length-t): Q(1) for t in range(length)}
        alpha = -Q(length-1, length+1)
        h = {(0, 1): Q(1), (1, 0): alpha}
        value = energy(h)+energy(mul(h, f))
        require(value == Q(4*length, length+1), 'two-coordinate shifted minimum')
        exact_h = {(0, 1): Q(1), (1, 0): Q(-1)}
        require(mul(exact_h, f) == {(0, length+1): Q(1), (length, 1): Q(-1)},
                'descending-graph repair retains the terminal')
        shifted_rows.append({'N':length, 'anchor_0_energy':length+1,
                             'anchor_1_energy':str(value)})

    # First control with an actual source and a permitted fixed shifted anchor.
    f4 = {(0, 4): Q(1), (1, 2): Q(1)}
    h4 = {(0, 2): Q(1), (1, 0): Q(-1, 3)}
    require(energy(h4)+energy(mul(h4, f4)) == Q(8, 3),
            'actual source-4 shifted Schur correction')

    report = {'standing':'finite exact checks only; uniform estimates remain open',
              'checks':dict(counts),
              'outer_source_4':{'N':2, 'lambda':str(lam),
                                'leakage_without_sqrt_lambda':str(expected),
                                'leakage_norm_squared':str(leakage_squared),
                                'all_selected_projectors_zero':True},
              'shifted_schur_control':shifted_rows,
              'actual_source_4_shifted_energy':'8/3'}
    return report
