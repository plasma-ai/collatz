"Small exact checks of the guarded-run and mixed-window identities; no enlarged band census.\n\nRun from the repository root under the documented evidence driver.  All inputs\nare explicit mathematical fixtures or periodic words of at most eight letters."

import os


def need(ok, message):
    if not ok:
        raise AssertionError(message)


from fractions import Fraction as Q
from itertools import product
import json
from math import log2
from pathlib import Path

HERE = Path(os.environ["P5_MARKED_RUN_OUTPUT"])


def depth(z):
    return (z & -z).bit_length() - 1 if z else -1


def trace(z, cap=20000, sign=1):
    """Return exit-inclusive and terminal-guarded costs, plus the legal word."""
    start = z
    word, internal, total = ([], 0, 0)
    while z >= 4 and depth(z) in (2, 3):
        d = depth(z)
        word.append(d)
        z = (3**d * z + sign * 2**d) // 2 ** (d + 1)
        total += d + 1
        if not (z >= 4 and depth(z) in (2, 3)):
            return dict(start=start, exit_cost=total, internal_cost=internal, word=word, endpoint=z)
        internal = total
        if total > cap:
            raise RuntimeError("finite test exceeded its explicit cutoff")
    return dict(start=start, exit_cost=0, internal_cost=0, word=[], endpoint=z)


def affine(word):
    j, k, e = (0, 0, 0)
    for d in word:
        e = 3**d * e + 2 ** (j + d)
        j += d + 1
        k += d
    return (j, k, e)


def periodic_tests():
    """Prescribed near-periodic lifting test, with true least residues too.

    For each nonempty period p of length <=8 and repetitions 1..32,
    the fixed point -E/(3^K-2^J) is reduced modulo 2^(rJ+4).
    This adds four terminal guard bits.  Its least positive representative
    has at least the specified repeated prefix whenever it is in D.
    Also test the smallest congruent integer above 2^ceil(rJ/2), as
    the half-precision height condition.  These are two different height restrictions.
    """
    best, forced_best, over = (None, None, [])
    tested = 0
    for length in range(1, 9):
        for p in product((2, 3), repeat=length):
            j, k, e = affine(p)
            den = 3**k - 2**j
            need(den > 0 and den % 2, "den > 0 and den % 2")
            for repetitions in range(1, 33):
                m = repetitions * j
                mod = 2 ** (m + 4)
                least = -e * pow(den, -1, mod) % mod
                if least < 4:
                    least += mod
                lower = 2 ** ((m + 1) // 2)
                forced = least + max(0, (lower - least + mod - 1) // mod) * mod
                for is_forced, z in ((False, least), (True, forced)):
                    row = trace(z, cap=m + 10000)
                    need(
                        row["word"][: length * repetitions] == list(p) * repetitions,
                        "row['word'][:length * repetitions] == list(p) * repetitions",
                    )
                    need(row["internal_cost"] >= m, "row['internal_cost'] >= m")
                    need(den * z + e >= 2**m, "den * z + e >= 2 ** m")
                    need(
                        2 ** (2 * row["internal_cost"]) < z**3,
                        "2 ** (2 * row['internal_cost']) < z ** 3",
                    )
                    score = row["internal_cost"] / log2(z)
                    item = dict(
                        period=list(p),
                        repetitions=repetitions,
                        forced_lower=is_forced,
                        source=z,
                        prefix_cost=m,
                        **{key: row[key] for key in ("exit_cost", "internal_cost", "endpoint")},
                        ratio=score,
                    )
                    if is_forced:
                        if forced_best is None or score > forced_best["ratio"]:
                            forced_best = item
                    elif best is None or score > best["ratio"]:
                        best = item
                    if score > 1 + 2 * log2(3) / 3:
                        over.append(item)
                tested += 1
    return dict(
        periods=510,
        tests=tested,
        repetitions=[1, 32],
        certified_internal_ratio_below="3/2",
        best=best,
        forced_best=forced_best,
        above_bilateral_threshold=over,
    )


def rounding_branches():
    """All one-step rounded real-window branches, by exact rational intervals."""
    h = Q(1, 11)
    result = {}
    for d, numerator, denominator in ((2, 9, 8), (3, 27, 16)):
        lam = Q(numerator, denominator)
        rows = []
        for residue in range(denominator):
            for integer in range(-2, numerator + 3):
                beta = integer - lam * residue
                lo = max(Q(0), -beta / lam)
                hi = min(h, (h - beta) / lam)
                if lo <= hi:
                    rows.append(
                        dict(residue=residue, beta=str(beta), error_interval=[str(lo), str(hi)])
                    )
        result[d] = rows
    need(len(result[2]) == 1, "len(result[2]) == 1")
    need(
        {r["residue"] for r in result[3]} == {0, 3, 6, 13},
        "{r['residue'] for r in result[3]} == {0, 3, 6, 13}",
    )
    u = Q(10, 11)
    next_value = Q(27, 16) * u
    frac = next_value - next_value.numerator // next_value.denominator
    need(frac == Q(47, 88) < Q(10, 11), "frac == Q(47, 88) < Q(10, 11)")
    start = Q(65, 11)
    need(Q(10) - Q(27, 16) * start == Q(5, 176), "Q(10) - Q(27, 16) * start == Q(5, 176)")
    need(0 < Q(5, 176) < h, "0 < Q(5, 176) < h")
    result["all_three_source_one"] = dict(U=str(u), rhoU=str(next_value), fractional_part=str(frac))
    return result


def fixture_tests():
    fixtures = []
    for b, z, aa, bb, y in (
        (27, 183899228, 3, 4, 15927484),
        (60, 1894678419396876008, 11, 6, 22459240852957864),
    ):
        j, k = (3 * aa + 4 * bb, 2 * aa + 3 * bb)
        row = trace(y)
        need(row["internal_cost"] < j, "row['internal_cost'] < j")
        fixtures.append(dict(band=b, current=z, candidate=y, J=j, K=k, trace=row, accepted=False))
    short = trace(4)
    need(
        (short["exit_cost"], short["internal_cost"], short["endpoint"]) == (3, 0, 5),
        "(short['exit_cost'], short['internal_cost'], short['endpoint']) == (3, 0, 5)",
    )
    pd = []
    for x in (2, 6, 10, 14):
        d0, d1 = (depth(x + 1), depth(x // 2 + 1))
        need(3 * d1 - 2 > 3 * d0, "3 * d1 - 2 > 3 * d0")
        pd.append(dict(x=x, d0=d0, d1=d1))
    return dict(decoder_false=fixtures, exit_guard=short, pd_failure=pd)


def two_place_test():
    value = Q(1, 11)
    rows = []
    j, k = (0, 0)
    for n in range(1, 25):
        j, k = (4 * n, 3 * n)
        partial = sum((Q(16, 27) ** i / 27 for i in range(n)))
        need(partial == value * (1 - Q(16, 27) ** n), "partial == value * (1 - Q(16, 27) ** n)")
        mod = 2**j
        v2 = partial.numerator * pow(partial.denominator, -1, mod) % mod
        need(v2 == pow(11, -1, mod), "v2 == pow(11, -1, mod)")
        need(v2 != 16 * pow(11, -1, mod) % mod, "v2 != 16 * pow(11, -1, mod) % mod")
        rows.append(dict(n=n, modulus=mod, partial=str(partial), residue=v2))
    return dict(
        all_three_real_and_2adic_value="1/11",
        checks=rows,
        corrected_series="u_0 = sum_{d_i=3} 2^J_i / 3^(K_i+3) in Q_2",
    )


def main():
    results = dict(
        fixtures=fixture_tests(),
        rounding=rounding_branches(),
        two_place=two_place_test(),
        periodic=periodic_tests(),
    )
    (HERE / "guarded_runs.json").write_text(json.dumps(results, indent=2) + "\n")
    print(
        json.dumps(
            {
                "fixtures": results["fixtures"],
                "rounding": results["rounding"],
                "periodic": results["periodic"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
