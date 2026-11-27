"""Exact witnesses for the phase-weighted core-potential test.

All outputs are rational lower bounds for the full, untruncated operator.
The bound max(3/4, 1-3*x*x) is below both exp(-sin(pi*x)^2/4)
and 1-sin(pi*x)^2/4. No numerical trigonometry is used.
This tests a proposed potential family, not the Fourier hypothesis.
"""

from fractions import Fraction as F


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def v2(r):
    need(r != 0, "nonzero integer residue")
    t = abs(r)
    return (t & -t).bit_length() - 1


def center(r, q):
    r %= q
    return r - q if 2 * r > q else r


def successor(N, r, b):
    q = 3 ** (N - 2)
    return center(r * pow(2, -b, q), q)


def phase_lower(N, r):
    x = F(r, 3**N)
    return max(F(3, 4), 1 - 3 * x * x)


def pair_probability(b):
    return F(b - 1, 2**b)


def monomial(N, r, a, u, v):
    d = v2(r)
    R = abs(r) >> d
    return F(3) ** (a * N) * F(2) ** (u * d) * F(R) ** v


def weight(N, r, terms):
    return sum((F(c) * monomial(N, r, a, u, v)
                for c, a, u, v in terms), F(0))


def one_step_lower(N, r, terms, cutoff):
    total = F(0)
    for b in range(2, cutoff + 1):
        r1 = successor(N, r, b)
        total += pair_probability(b) * phase_lower(N - 2, r1) * weight(N - 2, r1, terms)
    return total / weight(N, r, terms)


def number(x):
    return {"exact": str(x), "approx": float(x)}


def ceil_two_thirds(N):
    lo, hi = 0, N
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**3 >= N**2:
            hi = mid
        else:
            lo = mid
    return hi


def coherent_corridor(N, oracle=False):
    """Sum every original-law path in a coherent, shrinking-conductor corridor.

    A coefficient at total height h is the exact path mass times 2^h.
    Two cumulative sums implement convolution by (b-1), b>=2.
    There is no height-tail error: paths leaving this event are excluded
    deliberately, so its probability is a lower bound, not a truncation claim.
    """
    q = 3**N
    M = ceil_two_thirds(N)
    D = q.bit_length() - 1 - 4 * M
    L = (D - 2 * M) // 4
    need(L > 0 and M > 4, "nonempty corridor")
    top = D - M
    coeff = [0] * (top + 1)
    coeff[0] = 1
    for j in range(1, L + 1):
        nxt = [0] * (top + 1)
        count, weighted = 0, 0
        floor = max(0, 4 * j - M)
        for h in range(2, top + 1):
            old = coeff[h - 2]
            count += old
            weighted += (h - 2) * old
            if h >= floor:
                nxt[h] = (h - 1) * count - weighted
        coeff = nxt
    bottom = max(0, D - 3 * M)
    numerator = sum(coeff[h] << (top - h) for h in range(bottom, top + 1))
    probability = F(numerator, 1 << top)
    kolmogorov = 1 - F(4 * L, (M - 4) ** 2)
    phase_product_lower = 1 - F(3 * L, 1 << (6 * M))
    need(0 < probability <= 1, "corridor probability")
    need(probability >= kolmogorov, "maximal variance lower bound")
    need(2 ** (D + 4 * M) <= q, "initial phase bound")
    need(0 < phase_product_lower <= 1, "phase product lower bound")
    if oracle:
        live = {0: F(1)}
        for j in range(1, L + 1):
            nxt = {}
            for old_h, mass in live.items():
                for b in range(2, top - old_h + 1):
                    h = old_h + b
                    if h >= max(0, 4 * j - M):
                        nxt[h] = nxt.get(h, F(0)) + mass * pair_probability(b)
            live = nxt
        direct = sum((mass for h, mass in live.items() if h >= bottom), F(0))
        need(direct == probability, "independent rational corridor recurrence")
    # For every retained point, 2^D/3^N <=2^-4M, 9^j<=2^4j,
    # and h>=4j-M. Hence abs(r_j)/q_j <=2^-3M with no modular wrap.
    return {"case": "complete_original_law_coherent_corridor", "N": N,
            "M": M, "initial_depth": D, "columns": L,
            "remaining_conductor": N - 2 * L,
            "terminal_depth_interval": [M, 3 * M],
            "probability": number(probability),
            "kolmogorov_lower": number(kolmogorov),
            "phase_product_lower": number(phase_product_lower),
            "weighted_mass_lower": number(probability * phase_product_lower)}


def checks():
    checks = 0
    witnesses = []
    # Unit core -> large odd core, at the fixed actual increment b=2.
    for m in [3, 7, 15, 31, 63]:
        N, q = m + 2, 3**m
        r1 = successor(N, 1, 2)
        need(r1 == (q + 1) // 4 and v2(r1) == 0, "unit-to-bulk formula")
        lower = pair_probability(2) * phase_lower(m, r1) * abs(r1)
        need(lower > 1, "positive core-size exponent obstruction")
        checks += 2
        witnesses.append({"case": "unit_to_large_odd_core", "N": N,
                          "source": 1, "successor": r1,
                          "weight": "abs(odd_core)", "row_ratio_lower": number(lower)})
    # The exact source retains its whole integer core. It is shallow quiet
    # for epsilon=1/8 and jumps to a deep quiet entry with probability 1/4.
    for m in [9, 17, 33, 65]:
        N, q = m + 2, 3**m
        D = q.bit_length() - 1 - 4
        r = (1 << (D + 2)) - q
        r1 = successor(N, r, 2)
        need(v2(r) == 0 and r % 3 != 0, "primitive odd source")
        need(r1 == 1 << D, "bulk-to-deep formula")
        need(8 * abs(r) <= 9 * q and 8 * r1 <= q, "both entries quiet")
        lower = pair_probability(2) * phase_lower(m, r1) * (1 << D)
        need(lower > 1, "positive depth exponent obstruction")
        checks += 4
        witnesses.append({"case": "shallow_quiet_to_deep_quiet", "N": N,
                          "source": r, "successor": r1, "successor_depth": D,
                          "event_probability": "1/4", "weight": "2^depth",
                          "row_ratio_lower": number(lower)})
    # Coherent ordinary divisions defeat a strict scale-independent row loss.
    # The omitted b>cutoff contribution is nonnegative, never set equal to zero.
    for m in [16, 32, 64, 128]:
        N, r, cutoff = 4 * m, 1 << m, m // 2
        constant = one_step_lower(N, r, [(1, 0, 0, 0)], cutoff)
        negative = one_step_lower(N, r, [(1, 0, -1, -1)], cutoff)
        mixed = one_step_lower(N, r, [(1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1)], cutoff)
        tail = F(cutoff + 1, 1 << cutoff)
        need(0 < constant < 1, "constant weight bound")
        need(negative > 1, "negative exponent coherent obstruction")
        need(9 * mixed > 1 - 2 * tail, "conductor factor has no extra row loss")
        checks += 3
        witnesses.append({"case": "coherent_source", "N": N, "depth": m,
                          "height_cutoff": cutoff, "omitted_probability": str(tail),
                          "constant_weight_ratio_lower": number(constant),
                          "negative_weight_ratio_lower": number(negative),
                          "nine_times_mixed_weight_ratio_lower": number(9 * mixed)})
    # Compare modular successor composition directly with one total-height
    # computation, and check negation. This uses the exact common frequency.
    for N in range(9, 26, 2):
        for r in [1, 2, -5, 32, -127]:
            r = center(r, 3**N)
            for b1 in range(2, 7):
                r1 = successor(N, r, b1)
                for b2 in range(2, 7):
                    r2 = successor(N - 2, r1, b2)
                    q2 = 3 ** (N - 4)
                    need(r2 == center(r * pow(2, -(b1 + b2), q2), q2), "common-core composition")
                    need(successor(N, -r, b1) == -r1, "negation control")
                    checks += 2
    # The same two forced transitions exist for every fixed grouping length.
    for block in range(1, 7):
        h = ((1 << (2 * block)) - 1) // 3
        for t in [1, 2]:
            n1 = 1 + t * (1 << (2 * block - 1))
            q = 3**n1
            N = n1 + 2 * block
            r = 1
            for k in range(block):
                r = successor(N - 2 * k, r, 2)
            need(r == (1 + h * q) // (1 << (2 * block)), "grouped unit-to-bulk formula")
            need(v2(r) == 0, "grouped bulk odd core")
            D = q.bit_length() - 1 - 2 * block - 4
            if D > 0:
                source = (1 << (2 * block + D)) - q
                r = source
                for k in range(block):
                    r = successor(N - 2 * k, r, 2)
                need(r == 1 << D, "grouped bulk-to-deep formula")
                checks += 1
            checks += 2
    for N in [64, 96, 128]:
        coherent_corridor(N, oracle=True)
        checks += 5
    corridors = [coherent_corridor(N) for N in [256, 512, 1024, 2048, 4096]]
    checks += 4 * len(corridors)
    return {"checks": checks, "witnesses": witnesses, "corridors": corridors}
