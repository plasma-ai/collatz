"""Exact exploratory checks for full quadratic CRT cosets and source price.

Run from the repository root under the memory wrapper.  All checks use
explicit exceptions and survive python -O.  This helper is called by the adjacent retained evidence entry point.
It imports maintained owner-relative source arithmetic; no cached output is a premise.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
from pathlib import Path
import importlib.util
import json
import sys

OWNER = Path(__file__).resolve().parents[1]
from util.resonant_source import add, conj, mul, norm, power, scale
from util.growing_digits import eta_power, root_eta

spec = importlib.util.spec_from_file_location("source_lift_pressure", OWNER / "main.py")
source = importlib.util.module_from_spec(spec)
spec.loader.exec_module(source)

CHECKS = 0
THETA = (F(0), F(1, 3))
R2 = F(9, 11)


def require(ok, label):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise RuntimeError(label)


def div(x, y):
    return scale(F(1) / norm(y), mul(x, conj(y)))


def modf(x, modulus):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def pi_mod(x, digits):
    """The eta-divisible prime, for a pi-integral element with 3-denominator."""
    u, v = map(F, x)
    D = lcm(u.denominator, v.denominator)
    h = max(0, source.vp(D, 3))
    odd = D // 3**h
    modulus = 3 ** (digits + h)
    num = (int(D*u) + int(D*v)*root_eta(digits+h)) % modulus
    require(num % 3**h == 0, "pi_integral modular argument")
    return (num // 3**h) * pow(odd, -1, 3**digits) % 3**digits


def pi_order(x):
    if x == (0, 0):
        return None
    u, v = map(F, x)
    D = lcm(u.denominator, v.denominator)
    h = source.vp(D, 3)
    # A nonzero quadratic algebraic integer's prime order is at most
    # the ternary order of its nonzero integer norm.
    U, V = int(D*u), int(D*v)
    bound = source.vp(U*U-U*V+3*V*V, 3)
    modulus = 3**(bound+1)
    value = (U + V*root_eta(bound+1)) % modulus
    require(value != 0, "prime valuation bounded by entire norm")
    return source.vp(value, 3)-h


def nearest_O(x):
    """Every minimizer in Z[eta], via the exact Euclidean quadratic form."""
    u, v = map(F, x)
    q0 = v.numerator // v.denominator
    best = None
    winners = []
    for q in range(q0-1, q0+3):
        center = u + (q-v)/2
        p0 = center.numerator // center.denominator
        for p in (p0, p0+1):
            error = add(x, (-p, -q))
            size = norm(error)
            if best is None or size < best:
                best, winners = size, [(p, q)]
            elif size == best:
                winners.append((p, q))
    require(best <= R2, "complete O covering radius 9/11")
    return best, sorted(set(winners))


def ceil_log_sqrt(q):
    q = F(q)
    n = (q.numerator.bit_length()-q.denominator.bit_length()) // 2
    def two_square(k):
        return F(2**(2*k)) if k >= 0 else F(1, 2**(-2*k))
    while two_square(n) < q:
        n += 1
    while two_square(n-1) >= q:
        n -= 1
    require(two_square(n-1) < q <= two_square(n), "exact square-root binary ceiling")
    return n


def full_coset(alpha, phi, C, binary, ternary):
    """All permitted corrections form base + 2^b eta^s theta O.

    Return EVERY correction of minimum complex norm, including ties.
    Congruences have no box truncation or omitted residue direction.
    """
    binary_target = scale(-1, div(add(alpha, (C, 0)), phi))
    M = 2**binary
    d0 = modf(binary_target[0], M)
    e0 = modf(3*binary_target[1], M)
    base = (F(d0), F(e0, 3))
    ternary_target = pi_mod(scale(-1, div(alpha, phi)), ternary)
    residual = (ternary_target-pi_mod(base, ternary))*pow(M, -1, 3**ternary) % 3**ternary
    base = add(base, (M*residual, 0))
    step = scale(M, mul(eta_power(ternary), THETA))
    distance, shifts = nearest_O(scale(-1, div(base, step)))
    outputs = []
    for z in shifts:
        c = add(base, mul(step, z))
        require(F(c[0]).denominator == 1 and F(3*c[1]).denominator == 1,
                "correction belongs to the ENTIRE fractional integer module")
        beta = add(alpha, mul(phi, c))
        require(all(modf(w, M) == 0 for w in div(add(beta, (C, 0)), phi)),
                "complete F4 binary CRT contact")
        require(pi_mod(div(beta, phi), ternary) == 0, "complete ternary CRT contact")
        require(norm(c) == norm(step)*distance <= R2*M*M*F(3**ternary, 3),
                "exact nearest correction and covering guarantee")
        outputs.append((beta, c))
    return outputs, distance


def norm_price(alpha, C):
    u, v = map(F, alpha)
    D = lcm(u.denominator, v.denominator)
    h = source.vp(D, 3)
    require(D == 3**h, "full least coordinate denominator")
    A, V = int(D*u), int(D*v)
    raw = [A*A-A*V+3*V*V, D*(2*A-V), D*D]
    content = reduce(gcd, raw)
    kappa = source.vp(content, 3)
    require(content == 3**kappa, "entire primitive content")
    J = [z//content for z in raw]
    value = source.evaluate(J, C)
    if value == 0:
        return dict(root=True, h=h, kappa=kappa, J=J)
    order = source.vp(value)
    require(order % 2 == 0, "inert binary norm order")
    r, s = pi_order(alpha), pi_order(conj(alpha))
    if h:
        require(min(r, s) == -h, "full denominator is the worst of BOTH primes")
        require(kappa == min(h, max(0, 2*h+r+s)), "exact split-prime primitive content")
    ratio = F(2**order, sum(map(abs, J)))
    require(ratio <= C*C, "one original integer consumer")
    return dict(root=False, h=h, kappa=kappa, pi=r, other_pi=s, order=order,
                ratio=str(ratio), gain=log2(ratio)/2, J=J,
                real=not v)


def bulk_trial(x0, start, bs, ss, weights=None, forced_initial=None):
    k = len(bs)
    require(k == len(ss), "digit schedules have same length")
    blocks = source.orbit_blocks(x0, 600)
    selected = blocks[start:start+k]
    require(len(selected) == k, "complete window exists")
    require(len({b['before'] for b in selected}) == k, "distinct finite block states")
    C = x0+1
    a, tail = source.window_data(blocks, start, start+k-1)
    B = sum(tail.values(), F(0))
    weights = [F(1)]*k if weights is None else list(map(F, weights))
    require(len(weights) == k and all(w > 0 for w in weights), "all complete real weight budgets")
    literals = [F(2**(z['L']+z['E'])*(2**z['r']-1),3**z['L']) for z in selected]
    mass = sum((w*z for w,z in zip(weights,literals)),F(0))
    G = source.vp(a.denominator, 3)
    sb = st = 0
    data = []
    initial = source.vp(C+a)
    H = G
    for block, b, s, weight in zip(selected, bs, ss, weights):
        require(b >= 1 and s >= 1, "positive bulk digits")
        L, T, r = block['L'], block['L']+block['E'], block['r']
        nu = source.vp(2**r-1, 3)
        m = L-G+st-nu
        q = R2*F(3**(m+s-1)) if m+s-1 >= 0 else R2/F(3**(1-m-s))
        q /= weight*weight
        debit = ceil_log_sqrt(q)
        initial = min(initial, T-debit-sb-b)
        H = max(H, L-nu+1)
        data.append((block, b, s, m, st, sb, debit, weight))
        sb += b
        st += s
    covering_initial = initial
    if forced_initial is not None:
        initial = forced_initial
    if initial < 0 or initial > source.vp(C+a):
        return dict(C=C, start=start, k=k, binary=bs, ternary=ss, affordable=False,
                    initial=initial, reason="initial clock outside paid source range")
    alpha = (a, F(0))
    distances = []
    ties = 0
    for stage, (block, b, s, m, prev_s, prev_b, debit, weight) in enumerate(data):
        T, L, r = block['L']+block['E'], block['L'], block['r']
        clock = initial+prev_b
        phi = scale(F(2**clock*(2**r-1), 3**L), eta_power(m))
        outputs, distance = full_coset(alpha, phi, C, b, s)
        # All nearest ties are returned.  This deterministic trajectory
        # follows the lexicographically first; it makes no global optimum claim.
        alpha, correction = outputs[0]
        ties += len(outputs)-1
        literal = F(2**T*(2**r-1), 3**L)
        bounded = norm(mul(phi, correction)) <= literal*literal*weight*weight
        if forced_initial is not None and not bounded:
            return dict(C=C, start=start, k=k, binary=bs, ternary=ss,
                        affordable=False, initial=initial, failed_stage=stage,
                        reason="exact full coset has no correction inside this real budget",
                        distance=str(distance))
        require(bounded, "complete perturbation bounded by weighted literal deposit")
        require(pi_order(alpha) is None or pi_order(alpha) >= prev_s+s-G,
                "bulk ternary valuation survives")
        require(all(F(z/F(2**(clock+b))).denominator % 2 for z in add(alpha, (C,0))),
                "bulk binary valuation survives")
        distances.append(str(distance))
    row = norm_price(alpha, C)
    require(row['h'] <= H, "full two-prime denominator bound")
    K0 = min(H, max(0, H-G+st))
    promised = F(2**(2*(covering_initial+sb))*3**K0, 3**(2*H))/(1+a+mass)**2
    if not row['root']:
        require(F(row['ratio']) >= promised, "full primitive covering guarantee")
    last = selected[-1]
    T, L, nu = last['L']+last['E'], last['L'], source.vp(2**last['r']-1, 3)
    cap = F(2**(2*T)*3**(2*nu), 3**(2*L))*weights[-1]**2/R2/(1+a+mass)**2
    if st > G:
        cap /= 3**(st-G)
    require(promised <= cap, "all digit schedules obey the endpoint covering ceiling")
    after = last['before']//2**last['r']
    literal_previous, _ = source.window_data(blocks, start+k-1, start+k-1)
    softcap = (C+literal_previous)**2*weights[-1]**2/F(after*after)/R2/(1+a+mass)**2
    require(cap <= softcap, "carry 3-content is paid by actual post-even state")
    masscap = mass*mass/R2/(1+a+mass)**2
    require(cap <= masscap < 1/R2,
            "ENTIRE growing bulk covering guarantee has absolute ceiling 11/9")
    row.update(C=C, start=start, k=k, binary=bs, ternary=ss, affordable=True,
               initial=initial, H=H, G=G, binary_target=initial+sb,
               covering_initial=covering_initial, weights=list(map(str,weights)),
               ternary_target=st-G, promised_gain=log2(promised)/2,
               endpoint_cap=log2(cap)/2, after=after,
               distances=distances, nearest_ties=ties,
               alpha=[str(z) for z in alpha], mass=str(mass), literal_mass=str(B))
    return row


def compute():
    global CHECKS
    CHECKS = 0
    # Verify the nearest-point reduction against larger exact integer boxes.
    for den in (2, 3, 7, 11):
        for u in range(-den, den+1):
            for v in range(-den, den+1):
                x = (F(u,den), F(v,den))
                best, zs = nearest_O(x)
                brute = min(norm(add(x,(-p,-q))) for p in range(-4,5) for q in range(-4,5))
                require(best == brute, "nearest-point globality against expanded exact control")
    # A known fundamental Voronoi vertex attains the covering radius.
    require(nearest_O((F(8,11), F(5,11)))[0] == R2, "sharp covering-radius vertex")
    rows = []
    for x0 in (27, 2**16-1, 2**32-1):
        for k in (1, 2, 4, 8):
            for b, s in ((1,1), (2,1), (1,2), (3,3), (4,1), (1,4)):
                rows.append(bulk_trial(x0, 3, [b]*k, [s]*k))
    weighted = []
    pushed = []
    for x0 in (27, 2**16-1):
        for k in (2,4,8):
            for b,s in ((1,1),(2,1),(1,2),(3,3)):
                for weights in ([F(5)]*k, [F(2**j) for j in range(k)],
                                [F(1,2**j) for j in range(k)]):
                    weighted.append(bulk_trial(x0,3,[b]*k,[s]*k,weights))
                base = bulk_trial(x0,3,[b]*k,[s]*k,[5]*k)
                lo = base['initial']
                for clock in range(max(0,lo),max(0,lo)+9):
                    pushed.append(bulk_trial(x0,3,[b]*k,[s]*k,[5]*k,clock))
    # The original small-alphabet construction has long affordable windows
    # without an H1 premise. This does NOT price the final coefficient norm.
    affordable_windows = 0
    from util.growing_digits import binary_clearing
    require(3**5 < 2**8, "strict logarithm bound underlying automatic windows")
    for x0 in range(1,257):
        blocks = source.orbit_blocks(x0,500)
        for start in range(min(8,len(blocks))):
            T0 = blocks[start]['L']+blocks[start]['E']
            k = 1+T0//8
            chosen = blocks[start:start+k]
            if len(chosen) != k:
                continue
            a, _ = source.window_data(blocks,start,start+k-1)
            G = source.vp(a.denominator,3)
            clocks = []
            for j,z in enumerate(chosen):
                m = z['L']-G+j-source.vp(2**z['r']-1,3)
                clocks.append(z['L']+z['E']-binary_clearing(m)-j)
            t0 = min([source.vp(x0+1+a)]+clocks)
            require(t0 >= T0//8, "automatic linear-length paid original window")
            affordable_windows += 1
    # Every original guard is exact; a root is never a nonzero certificate.
    require(F(9*(7-7),4096) == 0, "source-seven guard remains zero")
    require(norm_price((-28,0),28)['root'], "rational norm source root retained")
    require(any(r['affordable'] and not r['root'] and F(r['ratio']) > 1/R2 for r in rows+weighted+pushed),
            "absolute covering ceiling is NOT an upper bound on actual primitive gains")
    return dict(checks=CHECKS, rows=rows, weighted=weighted, pushed=pushed,
                affordable_windows=affordable_windows)
