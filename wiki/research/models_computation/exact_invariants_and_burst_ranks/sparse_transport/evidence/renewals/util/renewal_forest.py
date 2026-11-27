"""Exact renewal inverse, full source words, complements and lifted tails."""
from fractions import Fraction
import json
import math
from pathlib import Path

import short_chains as chains

a = chains.a
need = chains.need
OCCUPIED = {}


def section(z):
    h = a.v2(z)
    if h < 6 or h % 3:
        return None
    r = h // 3
    u = z >> h
    if u % 8 != 5 or u % 3 == 0:
        return None
    return r, u


def forward(z):
    parsed = section(z)
    need(parsed is not None, "renewal domain")
    r, u = parsed
    top = 3 ** (2 * r + 1) * u + 1
    need(top % 8 == 0, "integer section map")
    return top // 8


def inverse(y):
    d = a.v3(8 * y - 1)
    if d < 5 or d % 2 == 0:
        return None
    r = (d - 1) // 2
    u = (8 * y - 1) // 3**d
    z = 8**r * u
    need(section(z) == (r, u), "inverse lands in exact domain")
    need(forward(z) == y, "inverse replays")
    return z


def source_for_word(rs, lift=0):
    """One CRT encodes every renewal, with the original ternary guard.

    t_i=(A_i*t_0+C_i)/8**S_i. The final 7 mod8 condition implies
    all earlier guards by backward substitution. Keep positive originals.
    """
    pars = a.r2_parameters(1, 1, 4)
    aa, B, L, M, v0 = pars
    r0 = rs[0]
    mod3 = 9 * M
    a3 = (9 * v0 + 1) * pow(2, -(3 * r0 + 1), mod3) % mod3
    A, C, S = 1, 0, 0
    for r, s in zip(rs, rs[1:]):
        A, C = 3 * 9**r * A, 3 * 9**r * C + 3 * 8**S
        S += s + 1
    mod2 = 8 ** (S + 1)
    a2 = (7 * 8**S - C) * pow(A, -1, mod2) % mod2
    t0 = a3 + mod3 * ((a2 - a3) * pow(mod3, -1, mod2) % mod2)
    need(0 < t0 < mod2 * mod3, "least positive full source parameter")
    t0 += lift * mod2 * mod3
    v, rem = divmod(2 ** (3 * r0 + 1) * t0 - 1, 9)
    need(rem == 0 and (v - v0) % (2 * M) == 0, "original coupled guard")
    n, R, X, Y, z = a.r2_rebuild(1, 1, 4, v, pars)
    delta = 3 * 2 ** (89 + 3 * sum(rs) + 3 * (len(rs) - 1))
    least_R = R - lift * delta
    need(0 < least_R <= delta, "least source in exact arithmetic progression")
    m = (3 * n + 11) // 4
    need(a.word(m, L)[3] == Y, "original companion retained")
    ts = [t0]
    for r, s in zip(rs, rs[1:]):
        numerator = 3 * (9**r * ts[-1] + 1)
        nxt, rem = divmod(numerator, 8 ** (s + 1))
        need(rem == 0 and nxt % 8 == 7 and a.v3(nxt) == 1,
             "all exact renewal equations")
        ts.append(nxt)
    need(ts[-1] == (A * t0 + C) // 8**S, "closed affine itinerary")

    x = n
    min_ratio = Fraction(1)
    unpaid = True
    for _ in range(86):
        x = chains.native(x)
        unpaid &= a.rank(x) >= R
    need(x == 9 * 8**r0 * t0 - 5, "unchanged original prefix")
    qx = a.pi(n)
    need(qx[0] == 2, "original source weight is exactly 4/R squared")
    for _ in range(23):
        qx = a.Q(*qx)
    need(qx == a.pi(x), "fixed original Q clock 23")
    q_states = []
    for i, (r, t) in enumerate(zip(rs, ts)):
        need(x == 9 * 8**r * t - 5, "actual full-word boundary")
        for j in range(r):
            qx = a.pi(x)
            h = 2**qx[0] * qx[1] - 1
            need(h == x, "main chain canonical representative")
            decoded_j = (a.v3(h + 5) - (2 if i == 0 else 3)) // 2
            decoded_r = a.v2(h + 5) // 3 + decoded_j
            need(decoded_j == j and decoded_r == r, "unique internal clock decoding")
            q_states.append(qx)
            for _ in range(3 if j < r - 1 else 4):
                x = chains.native(x)
                unpaid &= a.rank(x) >= R
                min_ratio = min(min_ratio, Fraction(a.rank(x), R))
        qx = a.pi(x)
        h = 2**qx[0] * qx[1] - 1
        need(h == 3 * 9**r * t - 2, "exact canonical exit")
        need(a.v3(h + 5) == 1, "exit distinguished from internal chain")
        parity = a.v3(h + 2) % 2
        need(parity == (1 if i == 0 else 0), "initial/renewal exit distinction")
        q_states.append(qx)
        if i < len(rs) - 1:
            x = chains.native(chains.native(x))
            unpaid &= a.rank(x) >= R
            if i == 0:
                entry = (x + 5) // 27
                need(inverse(entry) is None, "first renewal entry has no renewal predecessor")
                need(a.v3(8 * entry - 1) == 2 * r0, "original source marker")
            else:
                prev = 8**r * (t // 3)
                curr = (x + 5) // 27
                need(forward(prev) == curr and inverse(curr) == prev, "two-sided later renewal")
    need(len(q_states) == len(set(q_states)), "no repeated Q state on full retained itinerary")
    for qx in q_states:
        previous = OCCUPIED.get(qx)
        need(previous is None or previous == n, "no unequal-time merger between distinct originals")
        OCCUPIED[qx] = n
    if min(rs) >= 9:
        need(unpaid, "all-large full original itineraries unpaid")
    return {
        "reserves": rs, "source": str(n), "R": str(R), "companion": str(m),
        "source_bits": n.bit_length(), "word_bits": 3 * (sum(rs) + len(rs) - 1) + 1,
        "unpaid": unpaid, "q_states": len(q_states), "last_unit_bits": ts[-1].bit_length(),
        "t0": str(t0), "entry_z": str(8**rs[1] * (ts[1] // 3)) if len(rs) > 1 else None,
        "source_lift": lift, "source_step": str(delta), "least_R": str(least_R),
    }


def complement(r, d, wmod8):
    """Leave the renewal guard without dropping the original rank."""
    pars = a.r2_parameters(1, 1, 4)
    aa, B, L, M, v0 = pars
    mod3 = 9 * M
    a3 = (9 * v0 + 1) * pow(2, -(3 * r + 1), mod3) % mod3
    mod2 = 2 ** (d + 3)
    a2 = (2**d * wmod8 - 1) * pow(9, -r, mod2) % mod2
    t = a3 + mod3 * ((a2 - a3) * pow(mod3, -1, mod2) % mod2)
    need(t % 8 == 7 and a.v3(t) == 0, "original short-chain guard")
    H = 9**r * t + 1
    need(a.v2(H) == d and (H >> d) % 8 == wmod8, "exact complement branch")
    v = (2 ** (3 * r + 1) * t - 1) // 9
    n, R, _, _, _ = a.r2_rebuild(1, 1, 4, v, pars)
    x = n
    unpaid = True
    for _ in range(86 + 3 * r + 3):
        x = chains.native(x)
        unpaid &= a.rank(x) >= R
    need(x == 27 * (H // 8) - 5, "literal complement boundary")
    need(section(H // 8) is None, "renewal guard actually fails")
    if d >= 4:
        need(x % 2 and a.v3(x + 1) == 0, "odd complement canonical rank")
        need(unpaid, "guard failure did not pay original")
    clock = 0
    while clock < 20000 and a.rank(x) >= R:
        x = chains.native(x)
        clock += 1
    need(clock < 20000, "finite complement diagnostic limit")
    return {"r": r, "d": d, "wmod8": wmod8, "source_bits": n.bit_length(),
            "source": str(n), "unpaid_at_guard_failure": unpaid,
            "later_first_rank_payment": clock}


def inverse_panel():
    count = 0
    for r in range(2, 16):
        for u in range(5, 4000, 8):
            if u % 3 == 0:
                continue
            z = 8**r * u
            y = forward(z)
            need(inverse(y) == z, "exact global inverse panel")
            count += 1
    for y in range(1, 250000):
        z = inverse(y)
        if z is not None:
            need(forward(z) == y, "every image integer reconstructed")
    return count


def run():
    OCCUPIED.clear()
    words = [[9, 9], [9] * 12, [9, 10] * 12,
             [9 + (i.bit_count() % 2) for i in range(48)],
             list(range(32, 49)), [32, 33, 64, 9, 27, 10, 40]]
    result = {
        "standing": "author exact tests, no infinite survival or extinction conclusion",
        "inverse_domain_panel": inverse_panel(),
        "words": [source_for_word(word, lift) for word in words for lift in range(3)],
        "controls": chains.controls(),
        "complements": [complement(32, d, w) for d, w in
                        ((4, 5), (5, 5), (7, 5), (8, 5), (9, 1), (9, 3), (9, 7), (12, 1))],
    }
    nested = []
    for word in words:
        parent = source_for_word(word[:-1])
        child = next(row for row in result["words"]
                     if row["reserves"] == word and row["source_lift"] == 0)
        delta_parent = int(parent["source_step"])
        lift, rem = divmod(int(child["least_R"]) - int(parent["least_R"]), delta_parent)
        need(rem == 0 and 0 <= lift < 8 ** (word[-1] + 1), "exact nested least-source digit")
        need(int(child["source_step"]) == delta_parent * 8 ** (word[-1] + 1),
             "exact nested source modulus")
        nested.append({"word_length": len(word), "new_reserve": word[-1], "least_source_digit": str(lift)})
    result["nested_cylinders"] = nested
    # The regular (nonleast) atoms in each cylinder have a fully uniform
    # fourth-power bound; no estimate for its least positive atom is used.
    for row in result["words"]:
        R, delta = int(row["least_R"]), int(row["source_step"])
        sample = sum((Fraction(16, (R + delta * j) ** 4) for j in range(1, 33)), Fraction(0))
        need(sample < Fraction(64, 3 * delta**4), "exact regular-lift energy bound")
        mass = sum((Fraction(4, (R + delta * j) ** 2) for j in range(1, 33)), Fraction(0))
        need(mass < Fraction(8, delta**2), "exact regular-lift positive mass bound")
    S = Fraction(1, 4096 * 4095)
    theta = S / 4096
    need(S == Fraction(1, 8**8) / (1 - Fraction(1, 4096)),
         "closed sum of reserve factors")
    need(theta < Fraction(1, 10**10), "regular lift remainder decays geometrically")
    result["regular_lift_factor"] = str(theta)
    result["regular_lift_mass_factor"] = str(Fraction(1, 64**2 * 63))
    result["distinct_Q_states_checked"] = len(OCCUPIED)
    return result
