"""Exact shadow prefixes, family domains and diagnostic rational shadows."""

import json
from fractions import Fraction as F
from math import gcd

from .checks import require
from .fixtures import CONTROLS, cycle_data, order2


def v2(x):
    x = F(x)
    require(x and x.denominator % 2, "domains: x and x.denominator % 2")
    a = abs(x.numerator)
    return (a & -a).bit_length() - 1


def step(x, m, c):
    return ((m * x + c) / 2, 1) if x.numerator % 2 else (x / 2, 0)


def odd(x, m, c):
    a = v2(m * x + c)
    return ((m * x + c) / (1 << a), a)


def word_point(aa, m, c):
    S, P = (0, 1)
    for a in aa:
        S = m * S + P
        P <<= a
    D = P - m ** len(aa)
    return (F(c * S, D), S, D)


def word_labels(aa, m, c):
    x, S, D = word_point(aa, m, c)
    out = []
    y = x
    for a in aa:
        out.append(y)
        z, b = odd(y, m, c)
        require(
            a == b and y > 0 and y.numerator % 2,
            "domains: a == b and y > 0 and y.numerator % 2",
        )
        y = z
    require(y == x, "domains: y == x")
    return (out, S, D)


def max_whole(xs, m, c):
    return max([*xs, *(m * x + c for x in xs)])


def neighbors(aa):
    """One adjacent unit move, including the cyclic seam, in either direction."""
    n = len(aa)
    seen = set()
    if n == 1:
        return
    for i, a in enumerate(aa):
        if a < 2:
            continue
        for j in ((i + 1) % n, (i - 1) % n):
            b = list(aa)
            b[i] -= 1
            b[j] += 1
            b = tuple(b)
            if b not in seen:
                seen.add(b)
                yield b


def shadow_cycle(rho, m, c):
    seen, xs, aa = ({}, [], [])
    while rho not in seen:
        if len(xs) >= 10000 or rho.numerator.bit_length() > 8192:
            return None
        seen[rho] = len(xs)
        xs.append(rho)
        rho, a = odd(rho, m, c)
        aa.append(a)
    d = seen[rho]
    return (d, xs[d:], aa[d:])


def branch_domain(x0, Q, target, R, bits, m, c):
    """Return domain for T^L(x0+Q*s) = target+R*s', given bits.

    All parameters are integers. Exact itinerary is enforced by its unique
    residue modulo 2^L. Endpoint membership imposes the further R bits.
    Result: least residue s0 modulo modulus, slope, intercept.
    """
    require(
        all(F(x).denominator == 1 for x in (Q, R)),
        "domains: all((F(x).denominator == 1 for x in (Q, R)))",
    )
    h, B = (0, 0)
    for j, p in enumerate(bits):
        if p:
            h += 1
            B = m * B + c * (1 << j)
    L = len(bits)
    M = (1 << L) * R
    A = m**h * Q
    V = m**h * F(x0) + B - (1 << L) * F(target)
    if V.denominator != 1:
        return None
    V = V.numerator
    g = gcd(A, M)
    if V % g:
        return None
    mod = M // g
    s0 = -V // g * pow(A // g, -1, mod) % mod if mod > 1 else 0
    start = F(x0) + Q * s0
    z = F(start)
    for p in bits:
        if z.numerator % 2 != p:
            return None
        z, _ = step(z, m, c)
    require(
        (z - target) / R == F(A * s0 + V, M),
        "domains: (z - target) / R == F(A * s0 + V, M)",
    )
    return (s0, mod, F(A, M), F(V, M), h, B)


def main():
    n_checked = 0
    for name, labels, m, c, terminal in CONTROLS:
        xs, aa = cycle_data(labels, m, c)
        n, E = (len(xs), sum(aa))
        D = (1 << E) - m**n
        integral = all(x.denominator == 1 for x in xs)
        b = order2(D)
        for j in range(n):
            rot, word = (xs[j:] + xs[:j], aa[j:] + aa[:j])
            a, q = (word[-1], E - word[-1])
            Q = 1 << q
            rho = rot[0] - F(c * Q, D)
            require(rho > 0, "domains: rho > 0")
            sh = shadow_cycle(rho, m, c)
            rec = {
                "source": name,
                "seam": j,
                "D": D,
                "b": b,
                "source_max": str(max_whole(xs, m, c)),
                "rho": str(rho),
            }
            if sh is not None:
                transient, cyc, ww = sh
                _, Sg, Dg = word_point(ww, m, c)
                require(F(c * Sg, Dg) == cyc[0], "domains: F(c * Sg, Dg) == cyc[0]")
                require(
                    Dg % abs(D) == 0 if integral else True,
                    "domains: Dg % abs(D) == 0 if integral else True",
                )
                nearby = []
                for aw in neighbors(ww):
                    z, _Snew, _Dnew = word_point(aw, m, c)
                    if z.denominator == 1:
                        yy, _, _ = word_labels(aw, m, c)
                        nearby.append(
                            {
                                "word": aw,
                                "cycle": list(map(str, yy)),
                                "max": str(max_whole(yy, m, c)),
                                "source": set(yy) == set(xs),
                            }
                        )
                rec["sibling"] = {
                    "type": [len(ww), sum(ww)],
                    "transient": transient,
                    "word": ww,
                    "S_mod_D": Sg % abs(D),
                    "S_mod_Dg": Sg % abs(Dg),
                    "neighbors_integral": nearby,
                }
            else:
                rec["sibling"] = "cap; no conclusion"
            k = a // b + 1
            Bexp = k * b
            t = F(c * ((1 << Bexp) - 1), D)
            require(t.denominator == 1, "domains: t.denominator == 1")
            z = rot[0] + t * Q
            K = q + Bexp
            zz, rr, odds = (z, rho, 0)
            bits, fullmax, meetings = ([], z, [])
            for L in range(K):
                require(
                    zz.numerator % 2 == rr.numerator % 2,
                    "domains: zz.numerator % 2 == rr.numerator % 2",
                )
                require(
                    zz - rr == F(c * m**odds * (1 << K - L), D),
                    "domains: zz - rr == F(c * m ** odds * (1 << K - L), D)",
                )
                if zz.numerator % 2:
                    fullmax = max(fullmax, m * zz + c)
                bits.append(rr.numerator % 2)
                zz, po = step(zz, m, c)
                rr, _ = step(rr, m, c)
                odds += po
                fullmax = max(fullmax, zz)
                for jj in range(n):
                    R = 1 << E - aa[jj - 1]
                    ss = (zz - xs[jj]) / R
                    if ss.denominator == 1 and ss >= 0:
                        meetings.append(
                            {
                                "L": L + 1,
                                "target": jj,
                                "s_bits": ss.numerator.bit_length(),
                                "zero": ss == 0,
                                "parameter_decreases": ss < t,
                                "value_decreases": zz < z,
                            }
                        )
            require(
                zz - rr == F(c * m**odds, D), "domains: zz - rr == F(c * m ** odds, D)"
            )
            require(
                zz.numerator % 2 != rr.numerator % 2,
                "domains: zz.numerator % 2 != rr.numerator % 2",
            )
            rec["canonical"] = {
                "k": k,
                "K": K,
                "odds": odds,
                "exit": str(zz) if K < 300 else "large",
                "exit_bits": zz.numerator.bit_length(),
                "phase_max_bits": fullmax.numerator.bit_length(),
                "meetings": meetings,
            }
            if integral:
                require(
                    gcd((D * rho).numerator, D) == 1,
                    "domains: gcd((D * rho).numerator, D) == 1",
                )
            if True:
                domains = []
                for L in sorted({E, E + 1, K}):
                    if L > K:
                        continue
                    for jj in range(n):
                        R = 1 << E - aa[jj - 1]
                        got = branch_domain(rot[0], Q, xs[jj], R, bits[:L], m, c)
                        if got is not None:
                            s0, modulus, slope, intercept, _, _ = got
                            image = slope * s0 + intercept
                            require(
                                image.denominator == 1,
                                "domains: image.denominator == 1",
                            )
                            canonical_in = (int(t) - s0) % modulus == 0
                            image_t = slope * t + intercept
                            image_increment = slope * modulus
                            require(
                                image_increment.denominator == 1,
                                "domains: image_increment.denominator == 1",
                            )
                            require(
                                image_increment.numerator % 2,
                                "domains: image_increment.numerator % 2",
                            )
                            domains.append(
                                {
                                    "L": L,
                                    "target": jj,
                                    "s0": str(s0) if L < 300 else "large",
                                    "modulus_bits": modulus.bit_length(),
                                    "slope": str(slope) if L < 300 else "large",
                                    "intercept": str(intercept),
                                    "canonical_in": canonical_in,
                                    "image_t": str(image_t) if L < 300 else "large",
                                }
                            )
                rec["return_domains"] = domains
            print(json.dumps(rec), flush=True)
            n_checked += 1
    print(json.dumps({"checked_seams": n_checked, "checks_completed": True}))
