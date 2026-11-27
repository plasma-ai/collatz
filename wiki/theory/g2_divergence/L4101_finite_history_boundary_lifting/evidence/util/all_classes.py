"""Construct every one of the 26 boundary classes with prescribed finite futures.

Past prefix, exact greedy root, boundary surplus, both band increments, and
initial/terminal depths are kept. Large endpoints remain exact exponential
expressions; rational logarithm intervals certify their actual bands.
"""

import itertools
from fractions import Fraction as F

from .last_three import LOG3, L2, U2, log_interval
from .prefix import affine, crt, log16, log27, require, v2


def log2_interval(r):
    shift = 0
    while r < 1:
        r *= 2
        shift -= 1
    while r >= 2:
        r /= 2
        shift += 1
    lo, hi = log_interval(r)
    return lo / U2 + shift, hi / L2 + shift


def prefix_data(u):
    J, K, E = affine(u)
    if 2 not in u:
        q = 0
    else:
        last2 = max(i for i, d in enumerate(u) if d == 2)
        q = sum(u[:last2])
    return J, K, E, K - q, q


def verify_centers():
    """Check whole coefficient/phase intervals, independently of chosen h."""
    margins = []
    for d in (2, 3):
        mult = F(3**d, 2 ** (d + 1))
        L = affine((2,) * 5 + (d,))[0]
        for k in (0, 1):
            for s in range(d - k):
                for delta in (0, 1):
                    if k > delta:
                        continue
                    tau = (
                        F(2, 3 ** (s + 1))
                        if not delta
                        else F(5 if k == 0 else 3, 2 * 3 ** (s + 1))
                    )
                    fraction = (mult + 2) / 4 if not delta else (mult + 1) / 4
                    tl, th = tau * F(199, 200), tau * F(201, 200)
                    ll = tau * fraction * F(199, 200) - F(5, 27**10)
                    lh = tau * fraction * F(201, 200) + F(5, 27**10)
                    ul, uh = ll / mult - F(1, 27**10), lh / mult
                    vals = [
                        ll - th / 2,
                        tl - lh,
                        ul - th / 2 ** (delta + 1),
                        tl / 2**delta - uh,
                        tl - F(1, 3 ** (s + 1)),
                        F(1, 3**s) - th,
                        tl / 2**delta - F(1, 3 ** (s + k + 1)),
                        F(1, 3 ** (s + k)) - th / 2**delta,
                    ]
                    require(
                        min(vals) > F(1, 1000),
                        ('uniform class margins', s, d, k, delta),
                    )
                    require(
                        11 * 2**L * tau * fraction / 100 > 264,
                        'coefficient interval length',
                    )
                    margins.append(min(vals))
    return min(margins)


def lift(u, cls, future, terminal):
    s, d, kappa, delta, initial = cls
    require(not future or future[0] == initial, 'initial depth')
    require(future or terminal == initial, 'empty future depth')
    J, K, E, t, q = prefix_data(u)
    H = 3**K
    B = 11 * E + 8 * 2**J
    tail = (2,) * 5 + (d,)
    L, O, G = affine(tail)
    C = 11 * G - 8 * 3**O
    tau0 = (
        F(2, 3 ** (s + 1))
        if delta == 0
        else F(5 if kappa == 0 else 3, 2 * 3 ** (s + 1))
    )
    multiplier = F(3**d, 2 ** (d + 1))
    fraction = (multiplier + 2) / 4 if delta == 0 else (multiplier + 1) / 4
    lam0 = tau0 * fraction
    lam_lo, lam_hi = lam0 * F(199, 200), lam0 * F(201, 200)
    scale = 11 * 2**L * 3**q
    lower, upper = lam_lo * scale, lam_hi * scale
    residues = [
        r
        for r in range(1056)
        if r % 3 == (2 if q else 1)
        and r % 32 in (20, 28)
        and r % 11 in (2, 6, 7, 8, 10)
    ]
    floor_lower = lower.numerator // lower.denominator
    candidates = [r + 1056 * ((floor_lower - r) // 1056 + 1) for r in residues]
    h = min(candidates)
    require(lower < h < upper, ('coefficient interval', cls, u))
    c = 3**t * h
    lam = F(c, 11 * 2**L * H)
    # Select the same good root condition as in the prefix construction.
    mod3 = 3 ** (q + 1)
    target3 = (B // 3**t + 11 * 3**q) * pow(2**J * h, -1, mod3) % mod3
    a3 = log16(target3, q)
    a11 = next(a for a in range(5) if c * pow(16, a, 11) % 11 == 8)
    T, V, Fcarry = affine(future)
    M = T + terminal + 1
    r = ((2 ** (T + terminal) - Fcarry) * pow(3, -V, 2**M)) % 2**M
    N = M + L - 2
    target2 = ((11 * 2 ** (L - 2) * r - C // 4) * pow(3**O * (c // 4), -1, 2**N)) % 2**N
    a2 = log27(target2, N - 1)
    a0 = crt(a3, 3**q, a11, 5)
    a0 = crt(a0, 5 * 3**q, a2, 2 ** (N - 2))
    period = 5 * 3**q * 2 ** (N - 2)
    # Choose an actual real phase, independently of the finite congruences.
    tau_lo, tau_hi = tau0 * F(199, 200), tau0 * F(201, 200)
    lg_lo = log2_interval(tau_lo)[1]
    lg_hi = log2_interval(tau_hi)[0]
    lg_mid = sum(log2_interval(tau0), F(0)) / 2
    for steps in range(10000):
        a = a0 + steps * period
        if a < 10:
            continue
        totalK = K + 3 * a + O
        low, high = (totalK * x for x in LOG3)
        candidate = (low + high) / 2 + lg_mid + F(1, 2)
        Bband = candidate.numerator // candidate.denominator
        if Bband - high > lg_lo and Bband - low < lg_hi:
            break
    else:
        raise AssertionError(('bounded phase search', u, cls, future, terminal))
    # Uniform exact finite-error bounds for a>=10, with no enormous power.
    error = F(5, 27**10)
    zl, zh = lam - error, lam + error
    ul, uh = zl / multiplier - F(1, 27**10), zh / multiplier
    require(zl > tau_hi / 2 and zh < tau_lo, 'actual endpoint band')
    require(
        ul > tau_hi / 2 ** (delta + 1) and uh < tau_lo / 2**delta,
        'actual predecessor band',
    )
    require(F(1, 3 ** (s + 1)) < tau_lo < tau_hi < F(1, 3**s), 'endpoint threshold')
    require(
        F(1, 3 ** (s + kappa + 1))
        < tau_lo / 2**delta
        < tau_hi / 2**delta
        < F(1, 3 ** (s + kappa)),
        'predecessor threshold',
    )
    require(s < d - kappa, 'boundary surplus')
    # Exact integer root and future cylinder checks.
    root_num = (2**J * c * pow(16, a, 33 * H) - B) % (33 * H)
    require(root_num == 11 * H, 'positive good root residue')
    modulus = 11 * 2 ** (L + M)
    numerator = (3**O * c * pow(27, a, modulus) + C) % modulus
    require(numerator % (11 * 2**L) == 0, 'endpoint integrality')
    require(numerator // (11 * 2**L) == r, 'full future cylinder')
    # A second check follows the actual finite tail and future on residues,
    # rather than relying only on the composed affine cylinder.
    precision = L + M
    modulus = 11 * 2**precision
    current = ((c * pow(27, a, modulus) - 8) % modulus) // 11
    for block in tail + future:
        require(v2(current) == block, 'literal modular departure')
        current = (3**block * current + 2**block) // 2 ** (block + 1)
        precision -= block + 1
        current %= 2**precision
    require(v2(current) == terminal, 'literal modular terminal')
    return dict(
        u=list(u),
        tail=list(tail),
        s=s,
        d=d,
        kappa=kappa,
        delta=delta,
        initial_depth=initial,
        future=list(future),
        terminal_depth=terminal,
        c=c,
        a=a,
        parameter_residue=a0,
        parameter_period=period,
        phase_steps=steps,
        b=Bband - 1,
        past=totalK,
        future_precision=M,
        future_residue=r,
        root_J=J,
        root_K=K,
        root_E=E,
        tail_J=L,
        tail_K=O,
        tail_E=G,
    )


def run():
    margin = verify_centers()
    classes = [
        (s, d, k, delta, e)
        for d in (2, 3)
        for k in (0, 1)
        for s in range(d - k)
        for delta in (0, 1)
        if k <= delta
        for e in (2, 3)
    ]
    records = []
    for u in ((), (2,), (3,), (2, 3, 2)):
        for cls in classes:
            initial = cls[-1]
            records.append(lift(u, cls, (), initial))
            for n in (1, 2):
                for rest in itertools.product((2, 3), repeat=n - 1):
                    for terminal in (2, 3):
                        records.append(lift(u, cls, (initial,) + rest, terminal))
    require(len(classes) == 26 and len(records) == 728, 'all-class coverage')
    return dict(
        classes=len(classes),
        constructions=len(records),
        max_a=max(r['a'] for r in records),
        max_phase_steps=max(r['phase_steps'] for r in records),
        minimum_margin=str(margin),
    )
