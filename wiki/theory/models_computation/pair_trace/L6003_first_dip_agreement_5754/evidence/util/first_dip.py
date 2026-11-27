"""Exact first-dip ceiling and its finite-to-seed reduction.

Local exact arithmetic helpers. Every check survives python -O.
The bounded result does not prove coefficient stopping or Collatz globally.
"""

from fractions import Fraction


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def extremal(a, multiplier=3):
    p, b, positions = 1, 0, []
    for _ in range(a):
        j = p.bit_length() - 1
        positions.append(j)
        b = multiplier * b + (1 << j)
        p *= multiplier
    t = p.bit_length()
    return t, p, b, positions


def affine(word, multiplier=3, sign=1):
    p, b, d = 1, 0, 1
    first_dip = None
    for t, bit in enumerate(word, 1):
        if bit:
            p, b = multiplier * p, multiplier * b + sign * d
        d *= 2
        if first_dip is None and p < d:
            first_dip = t
    r = (-b * pow(p, -1, d)) % d
    return p, b, d, r, first_dip


def direct(m, multiplier=3, sign=1, guard=2000):
    x, p, d = m, 1, 1
    for t in range(1, guard + 1):
        if x & 1:
            p *= multiplier
            x = (multiplier * x + sign) // 2
        else:
            x //= 2
        d *= 2
        if p < d:
            return t, x, p, d
    raise RuntimeError(f"no coefficient dip within guard at {m}")


def enumerate_bound(jmax=20):
    maxima, counts, nodes = {}, {}, 0
    stack = [(0, 0, 1, 0, 1)]  # t, odd count, P, B, D
    while stack:
        t, a, p, b, d = stack.pop()
        nodes += 1
        if t == jmax:
            continue
        for bit in (0, 1):
            aa, pp, bb = a + bit, p * (3 if bit else 1), 3*b+d if bit else b
            dd, tt = 2*d, t+1
            if pp < dd:
                counts[tt] = counts.get(tt, 0) + 1
                maxima[tt] = max(maxima.get(tt, 0), bb)
                et, ep, eb, _ = extremal(aa)
                require((et, ep) == (tt, pp), "first-dip Beatty level")
                require(bb <= eb, "exact maximal carry bounds each word")
            else:
                stack.append((tt, aa, pp, bb, dd))
    for t, b in maxima.items():
        a = next(a for a in range(t) if (3**a).bit_length() == t)
        require(b == extremal(a)[2], "extremal carry attained")
    return {"horizon": jmax, "nodes": nodes, "classes": sum(counts.values()),
            "counts": counts, "maximal_carries": maxima}


def finite_certificate(jmax=5754, nmax=1 << 20):
    p, b, a, top, top_at = 1, 0, 0, 0, None
    required_test_top = 0
    records = []
    while True:
        t = p.bit_length()
        d = (1 << t)-p
        bound = b//d
        if t > jmax:
            beyond = {"odd_count": a, "length": t, "ceiling": bound}
            break
        if t <= 259:
            required_test_top = max(required_test_top, bound)
        if bound > top:
            top, top_at = bound, (a, t)
            records.append({"odd_count": a, "length": t, "ceiling": bound})
        b = 3*b+(1 << (p.bit_length()-1))
        p *= 3
        a += 1
    require(top == 841477 and top_at == (2966, 4701), "bounded ceiling maximum")
    require(required_test_top == 4862, "ceiling through required count-test horizon")
    require(beyond == {"odd_count": 3631, "length": 5755, "ceiling": 1086054},
            "first boundary past chosen horizon")
    require(top <= nmax, "finite seed coverage")
    largest_chi, witness = 0, None
    for m in range(2, nmax + 1):
        t, y, _, _ = direct(m)
        require(y < m, f"descent at first coefficient dip for seed {m}")
        if t > largest_chi:
            largest_chi, witness = t, m
    return {"horizon": jmax, "seed_cap": nmax, "ceiling_max": top,
            "ceiling_through_259": required_test_top,
            "ceiling_max_at": top_at, "first_uncovered_level": beyond,
            "max_seed_chi": largest_chi, "max_seed_chi_first_start": witness,
            "ceiling_records": records}


def controls():
    require(direct(1)[:2] == (2, 1), "ordinary start 1 must be excluded")
    # A carry-increasing swap does not decrease the least residue or margin.
    data = []
    for text in ("1110100", "1101100"):
        p, b, d, r, chi = affine(list(map(int, text)))
        y = (p*r+b)//d
        require(chi == 7 and direct(r)[:2] == (7, y), "swap is an actual first dip")
        data.append({"word": text, "P": p, "B": b, "D": d,
                     "r": r, "y": y, "margin": r*(d-p)-b})
    require([(v["B"], v["r"], v["margin"]) for v in data]
            == [(73, 7, 256), (85, 59, 2688)], "swap counterexample")
    # The maximal bound persists for multiplier 5 but the exclusion fails.
    p, b, d, r, chi = affine([1, 1, 1, 0, 0, 0, 0], 5)
    require((p, b, d, r, chi) == (125, 39, 128, 13, 7), "five cycle word")
    require(direct(13, 5)[:2] == (7, 13), "five literal non-descent at first dip")
    t5, p5, b5, _ = extremal(3, 5)
    require((t5, p5, b5, b5//((1 << t5)-p5)) == (7, 125, 61, 20),
            "five ceiling retains genuine obstructing seed")
    x, p = 5, 1
    for _ in range(3):
        if x & 1:
            x, p = (3*x-1)//2, 3*p
        else:
            x //= 2
    require(x == 5 and p == 9, "minus cycle has expanding period")
    # The proposed ceiling of one checks only the truncated possibilities;
    # changing multiplier cannot be hidden by reusing the plus-three result.
    return {"rearrangement_failure": data,
            "five_cycle": {"start": 13, "chi": 7, "landing": 13,
                           "word_carry": 39, "max_carry": 61, "max_ceiling": 20},
            "minus_cycle_multiplier": str(Fraction(9, 8))}
