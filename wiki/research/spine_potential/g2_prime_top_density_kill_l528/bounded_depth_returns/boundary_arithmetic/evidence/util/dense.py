"""Literal boundary histories and modular parameter lifting."""

from itertools import product
from .core import need, affine, D, K, step, greedy, val, fut


def lift_parameter(r, M):
    need(M >= 3 and r % 4 == 0, "open four-divisible cylinder")
    modulus = 2 ** (M + 1)
    target = (1 + 22 * r * pow(7, -1, modulus)) * pow(9, -1, modulus) % modulus
    need(target % 8 == 1, "target in principal odd-unit subgroup")
    t = 0
    # 729^(2^(j-3)) = 1+2^j (mod 2^(j+1)).
    for j in range(3, M + 1):
        small = 2 ** (j + 1)
        if pow(729, t, small) != target % small:
            t += 2 ** (j - 3)
        need(pow(729, t, small) == target % small, "bitwise parameter lift")
    need(0 <= t < 2 ** (M - 2), "least dyadic t")
    period = 2 ** (M - 1)
    n0 = 2 * t
    n = n0 + period * ((1 - n0) * pow(period, -1, 5) % 5)
    if n < 6:
        n += 5 * period
    need(n >= 6 and n % 5 == 1 and n % 2 == 0, "CRT parameter and positivity")
    need(
        (7 * (pow(3, 3 * n + 2, modulus) - 1) - 22 * r) % modulus == 0,
        "exact z residue certificate",
    )
    return n


def word_cylinder(w, e):
    J, k, C = affine(w)
    M = J + e + 1
    r = ((2 ** (J + e) - C) * pow(3**k, -1, 2**M)) % (2**M)
    need(r % 4 == 0, "P5 cylinder lies in four-divisible ball")
    return r, M


def literal(n, w, e):
    k = 3 * n + 2
    z = 7 * (3**k - 1) // 22
    r = (28 * 16**n - 8) // 11
    need(22 * z == 7 * (3**k - 1) and 11 * r == 28 * 16**n - 8, "integer formulas")
    need(D(r) and val(r, 2) == 3 and r % 3 == 1, "greedy root")
    p = r
    # Directly check every step for modest n only.
    for _ in range(n):
        need(val(p, 2) == 3, "literal depth-three past run")
        p = step(p)
    need(val(p, 2) == 2, "literal depth-two switch")
    u = p
    p = step(p)
    need(p == z and D(z), "actual boundary endpoint")
    b = z.bit_length() - 1
    kb = K(b)
    s = k - kb
    need(s in (0, 1), "two possible boundary surpluses")
    kap = kb - K(u.bit_length() - 1)
    need(0 <= s < 2 - kap, "first-boundary inequality")
    if n < 200:
        pk, pj, pw, pr = greedy(z)
        need((pk, pj, pr) == (k, 4 * n + 3, r), "literal maximal past")
        need(pw == (3,) * n + (2,), "greedy one-switch word")
    y = z
    for d in w:
        need(val(y, 2) == d, "prescribed future depth")
        y = step(y)
    need(val(y, 2) == e, "prescribed terminal depth")
    return {
        "n": n,
        "word": w,
        "terminal_depth": e,
        "b": b,
        "s": s,
        "kappa": kap,
        "z_bits": z.bit_length(),
        "past_odds": k,
        "past_time": 4 * n + 3,
    }


def run():
    modular = 0
    literal_rows = []
    samples = []
    # All P5 words through length three, both terminal depths, modularly.
    # Literal huge integers are deliberately avoided when n is large.
    for length in range(4):
        for w in product((2, 3), repeat=length):
            for e in (2, 3):
                r, M = word_cylinder(w, e)
                n = lift_parameter(r, M)
                samples.append(
                    {
                        "word": w,
                        "terminal_depth": e,
                        "residue": r,
                        "precision": M,
                        "n": n,
                    }
                )
                modular += 1
                if n <= 4000:
                    literal_rows.append(literal(n, w, e))
    # All residues up to 10 bits establish each lifted small cylinder,
    # independently of the special future grammar.
    for M in range(3, 11):
        for r in range(0, 2**M, 4):
            lift_parameter(r, M)
            modular += 1
    # Longer words, and both endpoint depths, checked without writing z_n.
    for length in (5, 10, 20, 40, 80):
        for w in (
            (2,) * length,
            (3,) * length,
            tuple(2 + (i % 2) for i in range(length)),
        ):
            for e in (2, 3):
                r, M = word_cylinder(w, e)
                n = lift_parameter(r, M)
                modular += 1
                samples.append(
                    {
                        "word_length": length,
                        "type": (
                            "all2"
                            if len(set(w)) == 1 and w[0] == 2
                            else "all3"
                            if len(set(w)) == 1
                            else "alternating"
                        ),
                        "terminal_depth": e,
                        "precision": M,
                        "n_bits": n.bit_length(),
                    }
                )
    # Explicit small witness kept as a literal seed and complete short future.
    n = lift_parameter(*word_cylinder((3, 3), 2))
    if n <= 4000:
        literal_rows.append(literal(n, (3, 3), 2))
    exact_exits = []
    for ell in range(11):
        w = (3,) * ell + (2,)
        residue, M = word_cylinder(w, 1)
        n = lift_parameter(residue, M)
        modular += 1
        rec = {"three_blocks": ell, "precision": M, "n": n, "prescribed_fut": 4 * ell}
        if n <= 4000:
            literal_rows.append(literal(n, w, 1))
            z = 7 * (3 ** (3 * n + 2) - 1) // 22
            need(fut(z)[0] == 4 * ell, "exact future exit at selected time")
            rec["literal_exit_checked"] = True
        exact_exits.append(rec)
    result = {
        "modular_lifts": modular,
        "literal_histories": len(literal_rows),
        "literal_rows": literal_rows,
        "samples": samples,
        "exact_exits": exact_exits,
    }
    return result
