"""Exact rational two-block source covers; every candidate needs native replay."""
from fractions import Fraction
from .blocks import B, block, require

def ceildiv(a, b):
    return -(-a // b)

def least_count(n, d):
    t, p = (1, d)
    while p < n + 2:
        t, p = (t + 1, p * d)
    return t

def eta(h, t, d):
    return min(Fraction(d + 2, 3 * d * d), Fraction(1, d * (1 << h)) + Fraction(4, d * (d - 2) * (1 << t)))

def windows(z, U, h, d=3, c=1):
    """Cover every x in the binade with B(x)>=x and B(B(x))=z>=x.

    Rows retain exact total T,A. Overlaps are deliberately not deduplicated
    until after certification.  No rounding or float is used.
    """
    require(z > 1 and z % 2 and (c in (-1, 1)) and (d in (3, 5)), 'Failed: z > 1 and z % 2 and (c in (-1, 1)) and (d in (3, 5))')
    lo, hi = (max(3, (1 << h) + 1), min(z, U, (1 << h + 1) - 1))
    if hi < lo:
        return []
    L, Lz = (least_count(lo, d), least_count(z, d))
    K = h + 1
    Tmax = K + (d ** K - 2).bit_length()
    rows = []
    for T in range(L + Lz, Tmax + 1):
        pairs = []
        for t1 in range(L, K + 1):
            t2 = T - t1
            if not Lz <= t2 <= (d ** t1 - 2).bit_length():
                continue
            e1, e2 = (eta(h, t1, d), eta(h, t2, d))
            if c == 1 and d ** t1 * (1 + e1) < 1 << K:
                continue
            if c == -1 and d ** t1 < 1 << K:
                continue
            prod = (1 + c * e1) * (1 + c * e2)
            pairs.append((t1, t2, prod))
        if not pairs:
            continue
        D = d ** T
        global_upper = max((p[2] for p in pairs)) if c == 1 else Fraction(1)
        upper_power = D * hi * global_upper / z
        Amax = (upper_power.numerator // upper_power.denominator).bit_length() - 1
        for A in range(2 * K, Amax + 1):
            feasible = [p for p in pairs if K + max(K, p[1]) <= A]
            if not feasible:
                continue
            N = z << A
            if c == 1:
                bound = max((p[2] for p in feasible))
                lower = ceildiv(N * bound.denominator, D * bound.numerator)
                upper = (N - 1) // D
            else:
                bound = min((p[2] for p in feasible))
                lower = N // D + 1
                upper = N * bound.denominator // (D * bound.numerator)
            lower, upper = (max(lower, lo), min(upper, hi))
            lower += 1 - lower % 2
            upper -= 1 - upper % 2
            if lower <= upper:
                rows.append(dict(h=h, T=T, A=A, lo=lower, hi=upper, candidates=(upper - lower) // 2 + 1))
    return rows

def check_small(bits=13):
    out = []
    for d, c in ((3, 1), (3, -1), (5, 1)):
        sources = {}
        for x in range(3, 1 << bits, 2):
            y = B(x, d, c)
            if y < x:
                continue
            z = B(y, d, c)
            if z >= x:
                sources.setdefault(z, []).append(x)
        found = 0
        for z, xs in sources.items():
            heights = {x.bit_length() - 1 for x in xs}
            for h in heights:
                ws = windows(z, (1 << bits) - 1, h, d, c)
                expected = [x for x in xs if x.bit_length() - 1 == h]
                candidates = {x for row in ws for x in range(row['lo'], row['hi'] + 1, 2)}
                for x in expected:
                    require(x in candidates, (d, c, z, x, h, ws))
                    b1, b2 = (block(x, d, c), block(B(x, d, c), d, c))
                    require(any((r['lo'] <= x <= r['hi'] and r['T'] == b1.t + b2.t and (r['A'] == b1.A + b2.A) for r in ws)), "Failed: any((r['lo'] <= x <= r['hi'] and r['T'] == b1.t + b2.t and (r['A'] == b1.A + b2.A) for r in ws))")
                got = [x for x in sorted(candidates) if B(x, d, c) >= x and B(B(x, d, c), d, c) == z]
                require(got == expected, (d, c, z, h, got, expected))
                found += len(got)
        out.append(dict(d=d, c=c, source_bound=1 << bits, endpoints=len(sources), recovered=found))
    return out
