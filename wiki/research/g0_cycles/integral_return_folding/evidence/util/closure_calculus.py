"""Exact author tests for finite anchors, landing profiles, and exchange repair.

No finite test alone claims a universal ordinary cycle exclusion.
All acceptance predicates remain active under python -O.
"""

from fractions import Fraction as F
from math import gcd
from tools import Checker

CHECK = Checker(quiet=True)


def require(ok, message):
    if not CHECK.check(message, bool(ok)):
        raise RuntimeError(message)


def bit_step(state, e):
    lam, beta = state
    parity = lam * e + beta
    require(parity.denominator % 2 == 1, "nonintegral bit state")
    f = parity.numerator % 2
    new_lam = lam * F(3) ** (f - e)
    return (new_lam, (3**f * beta + f - new_lam * e) / 2), f


def state_word(state, bits):
    emitted = []
    for bit in bits:
        state, f = bit_step(state, int(bit))
        emitted.append(str(f))
    return state, "".join(emitted)


def literal(word):
    return "".join("110" if c == "A" else "11100" for c in word)


def numerator(bits):
    n, k, a = 0, 0, 0
    for bit in bits:
        e = int(bit)
        n = 3**e * n + e * 2**a
        k += e
        a += 1
    return n, k, a


def macro_orbit(word):
    n, k, a = numerator(literal(word))
    delta = 2**a - 3**k
    x = F(n, delta)
    first = x
    vals = []
    for c in word:
        vals.append((x + 5) / 4)
        for bit in literal(c):
            require(x.denominator % 2 == 1, "bad rational domain")
            require(x.numerator % 2 == int(bit), "bad literal parity")
            x = (3 * x + 1) / 2 if bit == "1" else x / 2
    require(x == first, "closure failure")
    return vals, n, k, a, delta


def mechanical(r, s):
    length = r + s
    return "".join(
        "B" if (i + 1) * s // length > i * s // length else "A"
        for i in range(length)
    )


def native_cycle(multiplier, offset, start):
    x, vals = start, []
    while x not in vals and len(vals) < 1000:
        vals.append(x)
        x = (multiplier * x + offset) // 2 if x % 2 else x // 2
    require(x == start, "native control did not close")
    return vals


def finite_anchors():
    identity = (F(1), F(0))
    slopes = {F(a, b) for a in (1, 3, 5, 7, 9, 11) for b in (1, 3, 5, 7)}
    states = {(a, F(c, d)) for a in slopes for c in range(-4, 5) for d in (1, 3)}
    states.discard(identity)
    initial = set(states)
    found = None
    # This diagonal sample is only a first test; the theorem chooses three
    # lengths in a nested order and does not assert a diagonal escape.
    for n in range(1, 81):
        word = "1" * n + "10" + "1" * n + "10" + "1" * n
        images = {state_word(s, word)[0] for s in initial}
        if not images.intersection(states):
            found = n
            break
    require(found is not None, "no sampled finite-anchor escape")
    fixed_tests = []
    for lam in sorted(slopes):
        fixed = (lam, lam - 1)
        require(state_word(fixed, "1")[0] == fixed, "O fixed equation")
        state = state_word(fixed, "10")[0]
        require(state == (lam, (lam - 1) / 2), "Z equation")
        for j in range(160):
            new, _ = bit_step(state, 1)
            if new == state:
                require(state[0] <= 1, "Z/O limit slope exceeds one")
                require(lam >= 1, "small slope returns to fixed state")
                fixed_tests.append([str(lam), j, str(state[0])])
                break
            state = new
    return {"initial_states": len(initial), "escape_exponents": [found] * 3,
            "sampled_Z_O_fixed_limits": fixed_tests}


def segment_failures():
    # C=AB sends U=184 to 175, with every original shortcut bit literal.
    u = F(184)
    path = [4 * u - 5]
    for bit in literal("AB"):
        x = path[-1]
        require(x.denominator == 1 and x.numerator % 2 == int(bit), "integer path")
        path.append((3 * x + 1) / 2 if bit == "1" else x / 2)
    require((path[-1] + 5) / 4 == 175, "contracting endpoint")
    # gamma=log_256(243)<127/128; the claimed upper bound is already
    # smaller than 175 at this weaker gamma, by these exact powers.
    require(243**128 < 256**127, "gamma majorant")
    require(175**128 * 486 > 184**127, "height counterexample")
    # An arbitrary block C=BA may have a strict interior minimum.
    require(F(27 * 47 + 11, 32) == 40 and F(9 * 40, 8) == 45, "BA example")
    vals, *_ = macro_orbit("BA")
    require(vals == [F(99, 13), F(88, 13)], "rational BA cycle")
    return {"contracting_integer_path": [int(x) for x in path],
            "U_entry": 184, "U_exit": 175,
            "arbitrary_block_integer_U": [47, 40, 45],
            "BA_cycle_U": [str(x) for x in vals]}


def balanced_profiles():
    rows = []
    small = 0
    for s in range(2, 65):
        for r in range(s + 1, 2 * s):
            if gcd(r, s) != 1 or 3 ** (2 * r + 3 * s) >= 2 ** (3 * r + 5 * s):
                continue
            w = mechanical(r, s)
            vals, n, k, a, delta = macro_orbit(w)
            valleys = [vals[i] for i in range(len(w)) if w[i - 1] == "B"]
            require(max(valleys) / min(valleys) <= F(9, 8), "valley band")
            require(max(vals) / min(vals) < F(4, 3), "macro band")
            require(min(vals) > F(11, 5), "positive region")
            length = len(w)
            # Raising the intercept from 0 to 1/length changes exactly one
            # adjacent AB pair; gcd(r,s)=1 makes it a cyclic rotation.
            raised = "".join(
                "B" if ((i + 1) * s + 1) // length > (i * s + 1) // length else "A"
                for i in range(length)
            )
            changed = [i for i in range(length) if w[i] != raised[i]]
            require(len(changed) == 2 and changed[1] == changed[0] + 1,
                    "single adjacent mechanical exchange")
            require(raised in (w + w)[:-1], "exchange is not a rotation")
            require(11 % gcd(n, delta) == 0, "commutator gcd bound")
            require(all(v.denominator != 1 for v in vals), "balanced integral point")
            small += 1
    # Some large coprime counts, chosen by exact powers, with small defect.
    full_simple_pair_pin_profiles = 0
    for s in (101, 211, 278, 401, 809, 1601):
        candidates = [r for r in range(s + 1, 2 * s)
                      if gcd(r, s) == 1
                      and 3 ** (2 * r + 3 * s) < 2 ** (3 * r + 5 * s)]
        r = max(candidates)
        w = mechanical(r, s)
        vals, n, k, a, delta = macro_orbit(w)
        require(min(vals) >= 64, "profile lower pin")
        require(all(5 * vals[(i + 1) % len(w)] - 11 >= 27
                    for i, c in enumerate(w) if c == "B"), "profile dual pin")
        require(max(vals) / min(vals) < F(4, 3), "large band")
        require(11 % gcd(n, delta) == 0, "large gcd")
        # An intentionally coarse exact check of the held minimum bound.
        m = 4 * min(vals) - 5
        require((3 * m) ** 3 < 2 ** (18433 * 3) * k**17, "L2921 size inequality")
        if min(vals) >= 65536:
            full_simple_pair_pin_profiles += 1
            ww = w * 3
            for i in range(len(w)):
                if w[i - 1] != "B":
                    continue
                for p in (1, 2):
                    block = "A" * p + "B"
                    for j in (1, 2):
                        if ww[i:i + len(block) * j] != block * j:
                            continue
                        mm, dd, cc = 3 ** (2 * p + 3), 2 ** (3 * p + 5), 11 * 8**p
                        z = (mm - dd) * vals[i] + cc
                        zp = (mm - dd) * vals[(i + len(block) * j) % len(w)] + cc
                        require(abs(z) >= dd**j and abs(zp) >= mm**j,
                                "simple repeated-pair pin sizes")
                        require(z.numerator % dd**j == 0 and zp.numerator % mm**j == 0,
                                "localized exact pins")
        rows.append({"R": r, "S": s, "K": k, "U_min_approx": float(min(vals)),
                     "macro_band_approx": float(max(vals) / min(vals)), "g": gcd(n, delta)})
    require(full_simple_pair_pin_profiles > 0, "missing complete simple-pair pin example")
    return {"small_coprime_cells": small, "large_examples": rows,
            "full_simple_pair_pin_profiles": full_simple_pair_pin_profiles}


def landing_targets(r, s):
    for d in range(1, gcd(r, s) + 1):
        if r % d or s % d:
            continue
        rr, ss = r // d, s // d
        yield ("A" * rr + "B" * ss) * d
        for p in range(1, rr):
            for q in range(1, ss):
                yield ("A" * p + "B" * q + "A" * (rr - p) + "B" * (ss - q)) * d
        for j in range(2, rr + 1):
            if rr % j:
                continue
            p = rr // j
            for q in range(1, (ss - 1) // j + 1):
                yield (("A" * p + "B" * q) * j + "B" * (ss - q * j)) * d


def formal_target_failure():
    w = "AABBAABAB"
    n, k, a = numerator(literal(w))
    delta = 2**a - 3**k
    g = gcd(n, delta)
    require(g == 7, "wrong witness gcd")
    targets = sorted(set(landing_targets(w.count("A"), w.count("B"))))
    residues = [numerator(literal(t))[0] % g for t in targets]
    require(len(targets) == 13 and 0 not in residues, "missed landing-class target")
    return {"word": w, "K": k, "A": a, "N": n, "Delta": delta, "g": g,
            "targets": list(zip(targets, residues))}
