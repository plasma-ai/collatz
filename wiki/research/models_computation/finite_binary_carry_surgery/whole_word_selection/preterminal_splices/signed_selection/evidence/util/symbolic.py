"""Prime-adic canonical completion and exact comparison of every native primitive cut."""

from .common import require
from math import gcd
from functools import cmp_to_key
from .common import word, data, splice


def symbolic_seed(U, d):
    """Find the canonical exponent by lifting modulo 3^k, never build 2^e."""
    A, S, Q = data(U)
    k = U.count("1")
    require(k and gcd(d * S, 3) == 1, "k and gcd(d * S, 3) == 1")
    e = 0 if d * S % 3 == 1 else 1
    modulus, order = (3, 2)
    for j in range(1, k):
        modulus *= 3
        choices = [
            e + t * order
            for t in range(3)
            if pow(2, e + t * order, modulus) == d * S % modulus
        ]
        require(len(choices) == 1, "len(choices) == 1")
        e = choices[0]
        order *= 3
    floor = max(len(U), (A + d * S).bit_length())
    if e < floor:
        e += (floor - e + order - 1) // order * order
    require(
        pow(2, e, A) == d * S % A and e >= floor,
        "pow(2, e, A) == d * S % A and e >= floor",
    )
    bits_A = A.bit_length()
    require(e - bits_A >= (d * S).bit_length(), "e - bits_A >= (d * S).bit_length()")
    return dict(
        e=e, A=A, S=S, Q=Q, c_exponent=e - len(U), order=order, seed_bits=e - bits_A + 1
    )


def matching_certificates(src, tgt, d):
    ws, wt = (word(src), word(tgt))
    recs = []
    for j, z in enumerate(tgt):
        if z % 2 == 0:
            continue
        w = wt[j:] + wt[:j]
        for lr in range(1, min(len(src), len(tgt))):
            U, R = (w[:-lr], w[-lr:])
            for i, m in enumerate(src):
                if not (ws[i:] + ws[:i]).startswith(R):
                    continue
                end = (i + lr) % len(src)
                rot = src[end:] + src[:end]
                rec = splice(d, rot, len(src) - lr, U)
                require(
                    rec["Z"] == z and rec["in_interval"],
                    "rec['Z'] == z and rec['in_interval']",
                )
                require(rec["h"] != 0, "rec['h'] != 0")
                seed = symbolic_seed(U, d)
                require(seed["Q"] > max(src), "seed['Q'] > max(src)")
                y_residue = (
                    (pow(2, seed["e"], seed["A"] * seed["Q"]) - d * seed["S"])
                    % (seed["A"] * seed["Q"])
                    // seed["A"]
                )
                require(y_residue == z, "y_residue == z")
                entry = tgt[(j + len(U)) % len(tgt)]
                require(
                    seed["e"] >= (seed["Q"] * entry).bit_length(),
                    "seed['e'] >= (seed['Q'] * entry).bit_length()",
                )
                recs.append((lr, rec, seed))
    require(recs, "recs")
    max_r = max((x[0] for x in recs))

    def compare(left, right):
        l, r = (left[2], right[2])
        if l["seed_bits"] != r["seed_bits"]:
            return -1 if l["seed_bits"] < r["seed_bits"] else 1
        e = min(l["e"], r["e"])
        coef = r["A"] * 2 ** (l["e"] - e) - l["A"] * 2 ** (r["e"] - e)
        rhs = d * (r["A"] * l["S"] - l["A"] * r["S"])
        if coef:
            require(e > abs(rhs).bit_length(), "e > abs(rhs).bit_length()")
            return -1 if coef < 0 else 1
        return (rhs < 0) - (rhs > 0)

    best = min(recs, key=cmp_to_key(compare))
    best_positive = min((r for r in recs if r[1]["h"] > 0), key=cmp_to_key(compare))
    require(len(recs) == 1533 and max_r == 9, "complete primitive cut family")
    require(
        min(r[2]["e"] for r in recs) == 456387520,
        "least exponent differs from least seed",
    )
    require(
        (
            best[1]["U"],
            best[1]["R"],
            best[1]["n"],
            best[1]["m"],
            best[1]["h"],
            best[1]["Z"],
            best[1]["Delta"],
            best[1]["J"],
        )
        == (
            "1111001110101100011001111011010111100",
            "10110",
            875,
            877,
            -48,
            2171,
            1856180682775,
            -89096672773200,
        ),
        "least canonical seed cut",
    )
    require(
        best[2]
        == dict(
            e=456387523,
            A=94143178827,
            S=854062775131,
            Q=137438953472,
            c_exponent=456387486,
            order=62762119218,
            seed_bits=456387487,
        ),
        "least canonical seed exact descriptor",
    )
    require(
        tuple(map(str, best[1]["interval"])) == ("-10640/27", "877/32"),
        "least canonical seed whole height interval",
    )
    require(
        (
            best_positive[1]["U"],
            best_positive[1]["R"],
            best_positive[1]["n"],
            best_positive[1]["m"],
            best_positive[1]["h"],
            best_positive[1]["Z"],
        )
        == ("1101111001110101100011001111011010", "11110010", 11081, 11515, 38, 1847),
        "best positive-h cut",
    )
    require(
        best_positive[2]
        == dict(
            e=1526164257,
            A=10460353203,
            S=76376871583,
            Q=17179869184,
            c_exponent=1526164223,
            order=6973568802,
            seed_bits=1526164224,
        ),
        "best positive-h exact seed cost",
    )
    require(
        compare(best_positive, best) == 1, "strict seed-cost increase under positive h"
    )
    print(
        "all-primitive-cuts",
        dict(
            certificates=len(recs),
            max_R=max_r,
            min_U=len(tgt) - max_r,
            minimum_canonical_exponent=min((r[2]["e"] for r in recs)),
            selected_canonical_exponent=best[2]["e"],
            selected_U=best[1]["U"],
            selected_R=best[1]["R"],
            h=best[1]["h"],
            n=best[1]["n"],
            m=best[1]["m"],
            Z=best[1]["Z"],
            Delta=best[1]["Delta"],
            J=best[1]["J"],
            interval=tuple(map(str, best[1]["interval"])),
            seed_descriptor=best[2],
        ),
        flush=True,
    )
    print(
        "best-positive-h-canonical-seed",
        dict(
            U=best_positive[1]["U"],
            R=best_positive[1]["R"],
            h=best_positive[1]["h"],
            n=best_positive[1]["n"],
            m=best_positive[1]["m"],
            Z=best_positive[1]["Z"],
            seed_descriptor=best_positive[2],
            compared_with_unrestricted=compare(best_positive, best),
        ),
        flush=True,
    )
    lr, rec, seed = best
    j = tgt.index(rec["Z"])
    w = wt[j:] + wt[:j]
    for q in (2, 3):
        U = (w * q)[:-lr]
        larger = symbolic_seed(U, d)
        require(
            larger["c_exponent"] >= seed["c_exponent"],
            "larger['c_exponent'] >= seed['c_exponent']",
        )
        require(
            larger["seed_bits"] > seed["seed_bits"],
            "larger['seed_bits'] > seed['seed_bits']",
        )
        print(
            "repetition-seed-test",
            dict(
                repetitions=q,
                L=len(U),
                seed_bits=larger["seed_bits"],
                c_exponent=larger["c_exponent"],
            ),
            flush=True,
        )
    return recs
