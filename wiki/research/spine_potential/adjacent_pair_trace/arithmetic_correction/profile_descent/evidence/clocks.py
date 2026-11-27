"""Exhaust the precisely stated previous-depth affine-map classes.

No word-length cutoff is used. The proof reduces all clocks to the finite
potential assignments enumerated here; the paid factor bounds the slope.
"""

from fractions import Fraction as Q
from itertools import product

from util import affine, deposits, require


def enumerate_maps(depths, anchors, strict):
    first = anchors == 1
    denominator = 1 if first else 9
    residues = {2: 0, 3: 2, 4: 8} if first else {2: 0, 3: 5, 4: 53}
    c = {d: 2 ** (d - 2) - 3 ** (d - 2) for d in depths}
    slopes = {d: Q(3**d, 2 ** (d + 1)) for d in depths}
    solutions = []
    potentials = trials = guarded = 0
    k_ranges = [range(-r, 3) for r in depths[1:]]
    for ks in product(*k_ranges):
        k = dict(zip(depths, (0,) + ks))
        for ts in product((-1, 0, 1), repeat=len(depths) - 1):
            theta = dict(zip(depths, (0,) + ts))
            if max(theta.values()) - min(theta.values()) > 1:
                continue
            ell = {r: k[r] + theta[r] for r in depths}
            edges = {}
            for r, d in product(depths, repeat=2):
                length = d + 1 + ell[d] - ell[r]
                odds = d + k[d] - k[r]
                if not 0 <= odds <= length:
                    break
                edges[r, d] = (length, odds, deposits(length, odds))
            else:
                potentials += 1
                ratios = {r: Q(3) ** k[r] / Q(2) ** ell[r] for r in depths}
                entry = Q(1) if first else slopes[2]
                upper = max(denominator * 36 / (entry * slopes[r] * ratios[r])
                            for r in depths)
                maximum = (upper.numerator - int(strict)) // upper.denominator
                for numerator in range(1, maximum + 1):
                    trials += 1
                    a = {r: Q(numerator, denominator) * ratios[r] for r in depths}
                    powers = {r: 3 ** (r - 2 if first else r) for r in depths}
                    if any((a[r] * powers[r]).denominator != 1 for r in depths):
                        continue
                    choices = {}
                    for r in depths:
                        choices[r] = []
                        for carry in deposits(r + 1, r):
                            offset = (carry - a[r] * c[r]) / (2 ** (r + 1) - 3**r)
                            if (a[r] * residues[r] + offset).denominator == 1:
                                choices[r].append(offset)
                    for offsets in product(*(choices[r] for r in depths)):
                        guarded += 1
                        b = dict(zip(depths, offsets))
                        words = {}
                        for (r, d), (length, odds, possible) in edges.items():
                            carry = (Q(2) ** (length - d - 1) * a[d] * c[d]
                                     + 2**length * b[d] - 3**odds * b[r])
                            if carry not in possible:
                                break
                            words[f"{r},{d}"] = possible[carry]
                        else:
                            paid = ({str(r): a[r] * slopes[r] / 36 for r in depths}
                                    if first else
                                    {f"{u},{r}": a[r] * slopes[u] * slopes[r] / 36
                                     for u, r in product(depths, repeat=2)})
                            require(any(value < 1 if strict else value <= 1
                                        for value in paid.values()), "slope cutoff is paid")
                            equalities = []
                            for prefix, factor in paid.items():
                                if factor != 1:
                                    continue
                                ds = [int(d) for d in prefix.split(",")]
                                word = "".join("1" * d + "0" for d in ds)
                                length, _, carry = affine(word)
                                r = ds[-1]
                                source_offset = a[r] * (Q(carry, 2**length) + 5) / 36 + b[r]
                                equalities.append((prefix, str(source_offset)))
                            solutions.append({
                                "a": {r: str(a[r]) for r in depths},
                                "b": {r: str(b[r]) for r in depths},
                                "k": k, "ell": ell, "words": words,
                                "paid": {r: str(v) for r, v in paid.items()},
                                "equalities": equalities,
                            })
    return {"depths": depths, "anchors": anchors, "strict": strict,
            "potentials": potentials, "slope_trials": trials,
            "guarded_offsets": guarded, "solutions": solutions}


def run():
    result = []
    expected = {
        (1, True): (252, 13021, 498, 0, 0),
        (1, False): (252, 13258, 810, 84, 101),
        (2, True): (252, 105902, 3471, 0, 0),
        (2, False): (252, None, None, 60, 74),
    }
    for anchors, strict in expected:
        row = enumerate_maps((2, 3, 4), anchors, strict)
        equalities = [case for mapping in row["solutions"] for case in mapping["equalities"]]
        actual = (row["potentials"], row["slope_trials"], row["guarded_offsets"],
                  len(row["solutions"]), len(equalities))
        require(all(want is None or got == want
                    for got, want in zip(actual, expected[anchors, strict])),
                f"complete clock census {anchors, strict}: {actual}")
        require(all(Q(offset) == 0 for _, offset in equalities),
                "every paid equality returns the original source")
        result.append(row)
    for anchors, count in ((1, 9), (2, 39)):
        row = enumerate_maps((2, 3), anchors, True)
        require(row["potentials"] == 18 and len(row["solutions"]) == count,
                "two-depth positive-control census")
        if anchors == 1:
            require(any(mapping["a"] == {2: "17", 3: "34/3"}
                        and mapping["b"] == {2: "-5", 3: "-11/3"}
                        and set(mapping["paid"].values()) == {"17/32"}
                        for mapping in row["solutions"]), "repaired original-prefix map")
        result.append(row)
    return result
