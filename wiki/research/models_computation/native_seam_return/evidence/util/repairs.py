"""First-deviation cases, domain leakage and seven exact trajectory witnesses."""

import json
from fractions import Fraction as F
from math import gcd

from .checks import require
from .domains import branch_domain, neighbors, odd, step, v2, word_point
from .fixtures import CONTROLS, cycle_data


def follow_bits(z, bits, m, c):
    z = F(z)
    peak = z
    for p in bits:
        require(z.numerator % 2 == p, "repairs: z.numerator % 2 == p")
        if p:
            peak = max(peak, m * z + c)
        z, _ = step(z, m, c)
        peak = max(peak, z)
    return (z, peak)


def bits_from_exponents(aa):
    return [b for a in aa for b in [1] + [0] * (a - 1)]


def finite_orbit(z, m, c, cap=512):
    xs, seen, peak = ([], {}, F(z))
    z = F(z)
    while z not in seen:
        require(len(xs) < cap, "repairs: len(xs) < cap")
        seen[z] = len(xs)
        xs.append(z)
        peak = max(peak, m * z + c)
        z, _ = odd(z, m, c)
    return {
        "start": str(xs[0]),
        "transient": seen[z],
        "cycle": list(map(str, xs[seen[z] :])),
        "peak": str(peak),
        "odd_trace": list(map(str, xs)),
    }


def terminal_lift(bits, m, c, lower):
    """An integer following bits and reaching 2^q, by a discrete-log choice.

    Only the small test words below are searched. The unbounded existence proof
    uses the elementary primitive-root lifting calculation in the local_preliminaries research page.
    """
    h, B = (0, 0)
    for j, p in enumerate(bits):
        if p:
            h += 1
            B = m * B + c * (1 << j)
    modulus = m**h
    require(gcd(B, m) == 1, "repairs: gcd(B, m) == 1")
    L, q = (len(bits), 0)
    power = pow(2, L, modulus)
    while power != B % modulus:
        power = 2 * power % modulus
        q += 1
        require(q <= (m - 1) * m ** (h - 1), "repairs: q <= (m - 1) * m ** (h - 1)")
    period = (m - 1) * m ** (h - 1)
    while 1 << L + q <= B + modulus * lower:
        q += period
    z = ((1 << L + q) - B) // modulus
    endpoint, peak = follow_bits(z, bits, m, c)
    require(
        endpoint == 1 << q and z > lower, "repairs: endpoint == 1 << q and z > lower"
    )
    return (z, q, peak)


def main():
    cases, unit_moves, periodic_chains = (0, 0, 0)
    leak_rows = []
    lifts = []
    for name, labels, m, c, _ in CONTROLS:
        xs, aa = cycle_data(labels, m, c)
        n, E = (len(xs), sum(aa))
        D = (1 << E) - m**n
        for j in range(n):
            rot, aw = (xs[j:] + xs[:j], aa[j:] + aa[:j])
            a, q = (aw[-1], E - aw[-1])
            Q = 1 << q
            for s in range(1, 33):
                z = rot[0] + s * Q
                u = s * D + c
                beta = v2(u)
                up = F(u, 1 << beta)
                y = z
                for i in range(n - 2):
                    y, actual_a = odd(y, m, c)
                    require(actual_a == aw[i], "repairs: actual_a == aw[i]")
                y, actual_a = odd(y, m, c)
                if beta < a:
                    expected = ((1 << a - beta) * z - up) / m
                    val = aw[-2] + beta
                elif beta > a:
                    expected = (z - F(u, 1 << a)) / m
                    val = aw[-2] + a
                else:
                    extra = v2(z - up)
                    expected = (z - up) / (m * (1 << extra))
                    val = aw[-2] + a + extra
                require(
                    y == expected and actual_a == val,
                    "repairs: y == expected and actual_a == val",
                )
                cases += 1
            if all(x.denominator == 1 for x in xs) and abs(D) > 1:
                for ww in neighbors(aw):
                    xp, S, _ = word_point(ww, m, c)
                    require(
                        gcd(S, D) == 1 and xp.denominator == abs(D),
                        "repairs: gcd(S, D) == 1 and xp.denominator == abs(D)",
                    )
                    unit_moves += 1
            for r in range(1, 4):
                s = 1 << r * E
                y, peak = follow_bits(rot[0] + s * Q, bits_from_exponents(aw) * r, m, c)
                sp = (y - rot[0]) / Q
                require(
                    sp == m ** (r * n) and sp.numerator % 2,
                    "repairs: sp == m ** (r * n) and sp.numerator % 2",
                )
                periodic_chains += 1
            if j == 0 and all(x.denominator == 1 for x in xs):
                merged = aw[:-2] + [aw[-2] + aw[-1]]
                bits = bits_from_exponents(merged)
                domain = branch_domain(rot[0], Q, rot[0], Q, bits, m, c)
                require(domain is not None, "repairs: domain is not None")
                s0, mod, slope, intercept, _, _ = domain
                require(
                    mod == 1 << E and slope == F(m ** (n - 1), 1 << E),
                    "repairs: mod == 1 << E and slope == F(m ** (n - 1), 1 << E)",
                )
                require(
                    intercept == -F((m - 1) * rot[-1] + c, 1 << E),
                    "repairs: intercept == -F((m - 1) * rot[-1] + c, 1 << E)",
                )
                s = s0
                while s <= 0 or slope * s + intercept <= 0:
                    s += mod
                sp = slope * s + intercept
                y, peak = follow_bits(rot[0] + s * Q, bits, m, c)
                require(y == rot[0] + sp * Q, "repairs: y == rot[0] + sp * Q")
                leak = (sp - s0) % mod != 0
                require(
                    leak or (sp + m ** (n - 1) - s0) % mod != 0,
                    "repairs: leak or (sp + m ** (n - 1) - s0) % mod != 0",
                )
                leak_rows.append(
                    {
                        "source": name,
                        "input_class": [s0, mod],
                        "s": str(s),
                        "s_prime": str(sp),
                        "leaves_class": leak,
                        "peak": str(peak),
                    }
                )
                bits1 = bits + [1]
                z, q_tail, peak = terminal_lift(bits1, m, c, int(rot[0]) + Q)
                ss = (z - rot[0]) / Q
                require(
                    ss.denominator == 1 and ss > 0,
                    "repairs: ss.denominator == 1 and ss > 0",
                )
                require(v2(ss * D + c) > a, "repairs: v2(ss * D + c) > a")
                lifts.append(
                    {
                        "source": name,
                        "s_bits": ss.numerator.bit_length(),
                        "start_bits": z.bit_length(),
                        "q_tail": q_tail,
                        "start": str(z) if z.bit_length() < 200 else "large",
                    }
                )
    fixtures = [
        ("rat19", F(79, 5), 3, 1),
        ("rat23", F(143, 5), 3, 1),
        ("rat5_equal", F(19, 7), 3, 1),
        ("rat5_overlong", F(131, 7), 3, 1),
        ("production5_both_overlong", F(97), 5, 1),
        ("minus5_overlong", F(19), 3, -1),
        ("terminal_x3", F(29716530481), 3, 1),
    ]
    trajectories = {name: finite_orbit(z, m, c) for name, z, m, c in fixtures}
    print(
        json.dumps(
            {
                "first_deviations": cases,
                "nonintegral_unit_moves": unit_moves,
                "finite_source_chains": periodic_chains,
                "leakage": leak_rows,
                "terminal_lifts": lifts,
                "trajectories": trajectories,
            },
            indent=2,
        )
    )
