"""Exact endpoint identities, rational kernel counterexamples and signed first tests.

All inputs are local formulas and literal witnesses. No cached result is read.
Rational counterexample enclosures use only integers; other real sums are
explicitly exploratory.
"""

import bisect
import cmath
from fractions import Fraction
import json
import math

from signed_admission import coefficients, residue_set, require, verify_admission


ROWS = [(9, 8, 0), (2187, 2048, 0), (243, 128, 106)]


def kernel_mass(values, modulus, bandwidth):
    import numpy as np

    x = np.fromiter((min(v, modulus-v)/modulus for v in values), dtype=float)
    return float(((np.sinc(bandwidth*x)/np.sinc(x))**2).sum())


def lift_recursion():
    """Exact two-lift property, spectral splitting, and proposed one-step bounds."""
    checked = 0
    for p, q, r in ROWS:
        previous = None
        masses = []
        for L in range(1, 19):
            M, vals = residue_set(p, q, r, L)
            H = 2**(L-1)
            mass = kernel_mass(vals, M, H)
            if previous is not None:
                old_M, old_vals = previous
                counts = {}
                for v in vals:
                    residue = v % old_M
                    counts[residue] = counts.get(residue, 0)+1
                require(set(counts) == set(old_vals) and set(counts.values()) == {2},
                        "each admitted residue has exactly two lifts")
                if H % q == 0:
                    inherited = (2/q)*kernel_mass(old_vals, old_M, H//q)
                    primitive = mass-inherited
                    if L <= 10:
                        cs = coefficients(p, q, r, L)[1]
                        offset = r*sum(cs) % M
                        total = 0.0
                        for h in range(1, H):
                            if h % q:
                                z = cmath.exp(2j*math.pi*((h*offset) % M)/M)
                                for c in cs:
                                    z *= 1+cmath.exp(2j*math.pi*((h*c) % M)/M)
                                total += (1-h/H)*z.real
                        require(abs(primitive-2*total/H) < 1e-8*max(1, mass),
                                "primitive frequency splitting")
                        checked += 1
                else:
                    inherited, primitive = None, None
            else:
                inherited, primitive = None, None
            delta = None if not masses else mass-masses[-1]
            masses.append(mass)
            print(json.dumps({"p": p, "q": q, "r": r, "L": L,
                              "mass": mass, "increment": delta,
                              "contracted_wider_mass": inherited,
                              "primitive_increment": primitive}, sort_keys=True), flush=True)
            previous = (M, vals)
    print(json.dumps({"primitive_splitting_checks": checked}))


def local_clusters():
    """Test a spatially uniform majorant; distinguish it from the original origin."""
    for p, q, r in ROWS:
        for L in range(4, 21, 2):
            M, vals = residue_set(p, q, r, L)
            vals.sort()
            Y = (q//2)**L
            doubled = vals+[a+M for a in vals]
            right = 0
            maximum = 0
            start = None
            for left in range(len(vals)):
                right = max(left, right)
                while right < left+len(vals) and doubled[right]-doubled[left] <= Y:
                    right += 1
                if right-left > maximum:
                    maximum = right-left
                    start = vals[left]
            near_zero = bisect.bisect_right(vals, Y)-bisect.bisect_left(vals, 1)
            print(json.dumps({"p": p, "q": q, "r": r, "L": L,
                              "window": Y, "maximum_count": maximum,
                              "maximizing_start": start,
                              "positive_origin_count": near_zero}, sort_keys=True), flush=True)


def coarse_kernel_bounds(values, modulus, bandwidth, precision=10**9):
    """Rigorous rational bounds using 9 < pi**2 < 10, sin bounds.

    For x in [0,1/2], sin(pi*x) >= 3*x*(1-5*x*x/3).
    Numerator <= 1, so K <= M**6/[H**2*d**2*(3*M**2-5*d**2)**2].
    For H*x <= 1/2, sinc(H*x) >= 1-5*(H*x)**2/3;
    sinc(x) <= 1, giving the displayed lower bound. All arithmetic exact.
    """
    lower = 0
    upper = 0
    M, H = modulus, bandwidth
    M2 = M*M
    for v in values:
        d = min(v, M-v)
        if d == 0:
            lower += precision
            upper += precision
            continue
        if 2*H*d <= M:
            numer = precision*(3*M2-5*H*H*d*d)**2
            denom = 9*M2*M2
            lower += numer//denom
        numer = precision*M2**3
        denom = H*H*d*d*(3*M2-5*d*d)**2
        upper += min(precision, (numer+denom-1)//denom)
    return lower, upper, precision


def exact_charges():
    """Countertest one-step and primitive-frequency bounded charges."""
    bounds = {}
    primitives = {}
    for L in [4, 11, 12, 15, 16]:
        M, vals = residue_set(9, 8, 0, L)
        H = 2**(L-1)
        lo, hi, Q = coarse_kernel_bounds(vals, M, H)
        bounds[L] = (lo, hi, Q)
        print(json.dumps({"L": L, "S_interval_numerators": [lo, hi],
                          "denominator": Q}, sort_keys=True))
        if L in (12, 16):
            oldM, oldvals = residue_set(9, 8, 0, L-1)
            oldlo, oldhi, _ = coarse_kernel_bounds(oldvals, oldM, H//8)
            # R = S - S_old,wider/4.
            primitives[L] = (4*lo-oldhi, 4*hi-oldlo, 4*Q)
            print(json.dumps({"L": L,
                              "primitive_interval_numerators": [4*lo-oldhi, 4*hi-oldlo],
                              "denominator": 4*Q}, sort_keys=True))
    require(bounds[12][0]-bounds[11][1] > 2*Q,
            "exact refutation of per-level charge two")
    require(primitives[16][0]*45 > 238*primitives[16][2],
            "primitive charge exceeds rigorous kappa upper 238/45")
    for L in [11, 12]:
        _, vals = residue_set(9, 8, 0, L)
        ps = sorted(a for a in vals if 1 <= a <= 4**L)
        for a in ps:
            verify_admission(9, 8, 0, a, L)
        print(json.dumps({"exact_L": L, "positive_sources": ps}))
        require(len(ps) == (0 if L == 11 else 4), "exact count jump")


def count_periodic(vals, M, X):
    """Count positive ordinary members, including all complete periods."""
    require(X >= 0, "nonnegative counting endpoint")
    periods, rem = divmod(X, M)
    return periods*len(vals)+bisect.bisect_right(vals, rem)-bisect.bisect_right(vals, 0)


def count_joint(vals, M, X, p, residues):
    """Count ordinary members in specified p-residues by exact CRT periods."""
    require(X >= 0, "nonnegative counting endpoint")
    total = 0
    invM = pow(M, -1, p)
    for a in vals:
        for b in residues:
            k = ((b-a)*invM) % p
            least = a+M*k
            if least == 0:
                least = p*M
            if least <= X:
                total += 1+(X-least)//(p*M)
    return total


def endpoint_charges():
    """Test an exact amplitude-free diagnostic, including all endpoint payments.

    This is only the physical-space form of the signed recurrence: the missing
    discrepancy bound is not counted as a new supplier or a separate method.
    """
    checked = 0
    for p, q, r in ROWS:
        data = {0: (1, [0])}
        invq = pow(q, -1, p)
        targets = {invq*r % p, invq*(r+1) % p}
        for s in range(1, 19):
            M, vals = residue_set(p, q, r, s)
            vals.sort()
            data[s] = M, vals
            k = 0
            maxD = 0
            minD = 0
            maxX = None
            minX = None
            # Discrepancy over [1,X], X < q**s, scaled by p to be integer.
            for i, a in enumerate(v for v in vals if v > 0):
                k += int(a % p in targets)
                defect = p*k-2*(i+1)
                if defect > maxD:
                    maxD, maxX = defect, a
                if defect < minD:
                    minD, minX = defect, a
            print(json.dumps({"p": p, "q": q, "r": r, "s": s,
                              "prefix_defect_max_numerator": maxD,
                              "prefix_defect_min_numerator": minD,
                              "defect_denominator": p,
                              "maximizing_endpoint": maxX,
                              "minimizing_endpoint": minX}, sort_keys=True), flush=True)
            if s in (4, 8, 12, 16, 18):
                L, Y = s, (q//2)**s
                initial = count_periodic(vals, M, Y)
                X = Y
                weight = Fraction(1)
                defects = Fraction(0)
                boundaries = Fraction(0)
                trace = []
                for j in range(L):
                    depth = L-1-j
                    oldM, oldvals = data[depth]
                    nextX, rem = divmod(p*X+r, q)
                    full = count_periodic(oldvals, oldM, nextX)
                    joint = count_joint(oldvals, oldM, nextX, p, targets)
                    D = Fraction(joint)-Fraction(2, p)*full
                    boundary = int(rem == q-1 and (nextX+1) % oldM in oldvals
                                   and (nextX+1) % p == invq*(r+1) % p)
                    defects += weight*D
                    boundaries += weight*boundary
                    levelM, levelvals = data[depth+1]
                    require(count_periodic(levelvals, levelM, X) == joint+boundary,
                            "complete positive inverse count and endpoint")
                    trace.append([depth, X, nextX, str(D), boundary])
                    X = nextX
                    weight *= Fraction(2, p)
                    checked += 1
                base = weight*X
                require(base+defects+boundaries == initial,
                        "weighted discrepancy telescoping")
                require(base <= 1+Fraction(r, p-q)*Fraction(2, q)**L,
                        "paid base-term bound")
                require(boundaries <= Fraction(p, p-2), "all boundary mass")
                print(json.dumps({"p": p, "q": q, "r": r, "L": L,
                                  "ordinary_count": initial, "base": str(base),
                                  "weighted_discrepancy": str(defects),
                                  "boundary_payment": str(boundaries),
                                  "trace": trace}, sort_keys=True), flush=True)
    print(json.dumps({"complete_endpoint_checks": checked}))


def band_proliferation():
    """Exact band centers of the iterated Fourier recursion, without residues enumeration."""
    cases = [(9, 8, 1, 5), (9, 8, 2, 8), (9, 8, 3, 11),
             (9, 8, 4, 14), (2187, 2048, 1, 13),
             (243, 128, 1, 9), (243, 128, 2, 17)]
    for p, q, j, L in cases:
        H = 2**(L-1)
        M = q**(L-j)
        P = p**j
        require(P < H < M//2, "separated band scale")
        invP = pow(P, -1, M)
        seen = set()
        for h in range(1, P+1):
            k = (-h*pow(M, -1, P)) % P
            mapped = h*invP % M
            require(P*mapped == h+k*M, "exact rational band")
            # For every prior factor, its possible zero at half the modulus
            # would imply h = half that modulus, impossible in this band.
            for t in range(j):
                mod = q**(L-t)
                freq = h*pow(p, -t, mod) % mod
                invp = pow(p, -1, mod)
                require((2*freq*invp) % mod != 0 or freq == 0,
                        "unexpected vanished branch factor")
            seen.add(k)
        require(len(seen) == P, "all p**j centers occur")
        print(json.dumps({"p": p, "q": q, "depth": j, "L": L,
                          "band_centers": len(seen), "H": H,
                          "remaining_modulus": M}, sort_keys=True), flush=True)


def endpoint_controls():
    """Full binary control and exact full-period discrepancy cancellation."""
    checks = 0
    for p, q, r in ROWS+[(3, 2, 0), (5, 2, 0)]:
        for s in range(1, 7):
            M, vals = residue_set(p, q, r, s)
            vals.sort()
            targets = {pow(q, -1, p)*r % p, pow(q, -1, p)*(r+1) % p}
            for X in [0, 1, (q//2)**s, M//3, M-1, p*M+17]:
                d1 = p*count_joint(vals, M, X, p, targets)-2*count_periodic(vals, M, X)
                d2 = (p*count_joint(vals, M, X+p*M, p, targets)
                      -2*count_periodic(vals, M, X+p*M))
                require(d1 == d2, "complete CRT-period cancellation")
                require(abs(d1) <= p*2**(s+1), "generic discrepancy bound")
                checks += 1
            if q == 2:
                require(vals == list(range(M)), "full binary ceiling alphabet")
                require(count_periodic(vals, M, 1) == 1, "no growing count scale")
        if q == 2:
            v = 1
            for _ in range(100):
                e = (-p*v) % q
                newv = (p*v+e)//q
                require(e in (0, 1) and newv > v, "genuine positive ceiling control")
                v = newv
    # Reflection of the fixed native source v=-1 cannot be admitted as the
    # same positive recurrence. Its carry offset changes under reflection.
    require(8*(-1) == 9*(-1)+1, "nonpositive native fixed atom")
    require(8*1 != 9*1+1, "reflection does not preserve the signed recurrence")
    print(json.dumps({"endpoint_control_checks": checks,
                      "positive_full_binary_controls": [[3, 2, 1], [5, 2, 1]]}))
