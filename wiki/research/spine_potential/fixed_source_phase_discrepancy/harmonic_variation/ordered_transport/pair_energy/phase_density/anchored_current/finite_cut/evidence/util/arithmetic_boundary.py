"""Exact original-source, unpaid-feature and switched-pole witnesses.

All inputs are reconstructed here. Changing finite realizers check identities,
not existence of an infinite ordinary source or a hypothetical critical tie.
"""

from fractions import Fraction as F
from functools import lru_cache
import json

from .finite_centers import require, trajectory
from .window_banks import parity_floor


def valuation(value, prime):
    require(value != 0, "valuation has nonzero input")
    value = abs(value)
    depth = 0
    while value % prime == 0:
        value //= prime
        depth += 1
    return depth


@lru_cache(maxsize=None)
def rows(source, horizon):
    return trajectory(source, horizon)


def classify(row, cut, cap):
    x, _, lam, theta = row
    require(theta <= cut, "classify surviving source")
    slack = lam * cut - x
    for depth in range(cap + 1):
        gap = parity_floor(x, depth) - slack
        if gap > 0:
            bank4 = 2**depth * lam / gap
            require(bank4 >= lam, "selected bank dominates original weight")
            return depth, bank4
    return None, lam


def original_interfaces():
    complete, intervals = [], []
    expected = {(27, 22): [1, 27], (27, 55): [27],
                (31, 22): [1, 27, 31], (31, 55): [27, 31]}
    for anchor in (27, 31):
        for horizon in (22, 55):
            cut = rows(anchor, horizon)[-1][3]
            canonical_cut = F(3, 2) * cut
            originals = range(1, int(cut) + 1, 2)
            canonical = range(2, int(canonical_cut) + 1, 3)
            for n in range(1, horizon + 1):
                old_mask = {p for p in originals if rows(p, horizon)[n][3] <= cut}
                new_mask = {j for j in canonical
                            if rows(j, horizon - 1)[n - 1][3] <= canonical_cut}
                require(old_mask == {(2 * j - 1) // 3 for j in new_mask},
                        "complete original and shifted canonical populations")
                for p in old_mask:
                    j = (3 * p + 1) // 2
                    original = rows(p, horizon)[n]
                    shifted = rows(j, horizon - 1)[n - 1]
                    require(original[0] == shifted[0]
                            and original[2] == F(3, 2) * shifted[2]
                            and original[3] == F(2, 3) * shifted[3],
                            "actual original endpoint, phase and coefficient")
                    for cap in (4, 16):
                        ko, qo = classify(original, cut, cap)
                        kc, qc = classify(shifted, canonical_cut, cap)
                        require(ko == kc and qo == F(3, 2) * qc,
                                "same activating depth and original bank factor")
            terminal = sorted(old_mask)
            require(terminal == expected[(anchor, horizon)], "complete odd terminal mask")
            complete.append({"anchor": anchor, "H": horizon, "cut": str(cut),
                             "canonical_cut": str(canonical_cut), "mask": terminal})
        for horizon in (22, 55, 400, 2000):
            cut = rows(anchor, horizon)[-1][3]
            mask = []
            for p in range(17, 33):
                shift = valuation(p, 2) + 1
                path = rows(p, horizon)
                canonical, _, multiplier, _ = path[shift]
                x, _, lam, theta = path[-1]
                xx, _, ll, tt = rows(canonical, horizon - shift)[-1]
                require(canonical % 3 == 2, "original source reaches canonical output")
                require(x == xx and lam == multiplier * ll and theta == tt / multiplier,
                        "all sixteen original time and weight shifts")
                require((theta <= cut) == (tt <= multiplier * cut),
                        "source-dependent shifted cutoff retained")
                if theta <= cut:
                    mask.append(p)
            require(mask == ([27] if anchor == 27 else [27, 31]), "I16 terminal query")
            intervals.append({"anchor": anchor, "H": horizon, "mask": mask})
    return {"complete_odd": complete, "fixed_I16": intervals}


def paid_transitions():
    count = 0
    for cut, start, horizon in ((F(44), 6, 60), (F(50), 11, 75)):
        for cap in (0, 1, 4, 8, 16, 24):
            for source in range(2, int(cut) + 1, 3):
                path = rows(source, horizon)
                for n in range(start, horizon):
                    if path[n][3] > cut or path[n + 1][3] > cut:
                        continue
                    depth, bank4 = classify(path[n], cut, cap)
                    if depth is None:
                        continue
                    next_depth, next_bank4 = classify(path[n + 1], cut, cap)
                    require(next_depth is not None, "paid source stays paid at fixed cut")
                    if path[n][0] % 2:
                        require(next_depth == depth and next_bank4 == bank4,
                                "odd least-depth bank constancy")
                    elif depth:
                        require(next_depth == depth - 1 and next_bank4 == bank4 / 2,
                                "even least-depth drop with exact bank price")
                    else:
                        require(next_depth == 0 and next_bank4 < bank4,
                                "even zero-depth strict decrease")
                    count += 1
    require(count == 1146, "complete paid transition domain")
    return count


def terminal_entry():
    cut = rows(2, 22)[-1][3]
    old_cut = rows(2, 22)[21][3]
    mask = [j for j in range(2, int(cut) + 1, 3) if rows(j, 22)[22][3] <= cut]
    require(mask == [2, 41], "complete terminal source2 mask")
    require(rows(41, 22)[21][3] > old_cut, "companion41 is a terminal entry")
    weights = {j: rows(j, 22)[22][2] for j in mask}
    require(weights == {2: F(3**11, 2**22), 41: F(3**16, 2**22)},
            "terminal fourth powers include original entering weight")
    for j in mask:
        require(classify(rows(j, 22)[22], cut, 0)[1] == weights[j],
                "terminal cap-zero Psi equals complete mass")
    require(F(45, 100)**4 < weights[2] and F(178, 100)**4 < weights[41]
            and F(45 + 178, 100) > 2, "rational terminal mass lower bound exceeds two")
    return {"mask": mask, "fourth_powers": {j: str(v) for j, v in weights.items()}}


def local_feature_loops():
    witnesses = []
    for residue_depth in range(1, 5):
        for cap in (0, 1, 4, 12):
            length = cap + 1
            source = 2**(3 * length + 3) * 3**residue_depth - 5
            cut = F(source + 5)
            path = rows(source, 3 * length)
            features = []
            for k in range(length + 1):
                x, _, lam, _ = path[3 * k]
                expected_x = 2**(3 * length + 3 - 3 * k) * 3**(residue_depth + 2 * k) - 5
                require(x == expected_x and lam == F(9, 8)**k, "ordinary 110 block formula")
                features.append((valuation(x + 1, 2), x % (3**residue_depth), lam * cut - x))
            require(len(set(features)) == 1 and features[0][0] == 2 and features[0][2] == 5,
                    "exact local feature loop with coefficient gain")
            require("".join(str(row[0] % 2) for row in path[:-1]) == "110" * length,
                    "native parities of local counterexample")
            for n in range(4):
                x, _, lam, _ = path[n]
                require(parity_floor(x, cap) < lam * cut - x,
                        "entire first block unpaid at fixed depth cap")
            for n in (0, 3):
                require(parity_floor(path[n][0], cap) == 5 - 4 * F(8, 9)**cap,
                        "explicit unused finite-window depth")
            witnesses.append({"R": residue_depth, "K": cap, "m": str(source),
                              "gain": "9/8", "slack": "5"})
    return witnesses


def affine(word):
    power, carry, denominator = 1, 0, 1
    for bit in word:
        if bit == "1":
            power, carry = 3 * power, 3 * carry + denominator
        denominator *= 2
    return power, carry, denominator


def switched_history(words, itinerary):
    literal = "".join(words[i] for i in itinerary)
    power, carry, denominator = affine(literal)
    source = (-carry * pow(power, -1, denominator)) % denominator
    source = source or denominator
    path = rows(source, len(literal))
    require("".join(str(row[0] % 2) for row in path[:-1]) == literal,
            "native parity of full finite switch realizer")
    n, resets, initial_depth, terminal_depth = 0, 0, None, None
    old_pole, first_pole = None, None
    switch_product, coefficient_product = F(1), F(1)
    for i in itinerary:
        word = words[i]
        power, carry, denominator = affine(word)
        pole = F(carry, power - denominator)
        p, q = pole.numerator, pole.denominator
        x, xx = path[n][0], path[n + len(word)][0]
        d, v = valuation(q * x + p, 2), valuation(q * x + p, 3)
        dd, vv = valuation(q * xx + p, 2), valuation(q * xx + p, 3)
        require(q * xx + p == F(power, denominator) * (q * x + p),
                "actual positive pole affine identity")
        require(dd == d - len(word) and vv == v + word.count("1"),
                "source dyadic debit and ternary credit")
        require((q * x + p) // (2**d * 3**v) == (q * xx + p) // (2**dd * 3**vv),
                "remaining integer factor retained within block")
        if old_pole is None:
            initial_depth, first_pole = d, pole
        else:
            old_depth = valuation(old_pole.denominator * x + old_pole.numerator, 2)
            resets += d - old_depth
            switch_product *= (x + pole) / (x + old_pole)
        old_pole, terminal_depth = pole, dd
        coefficient_product *= F(power, denominator)
        n += len(word)
    require(n == initial_depth + resets - terminal_depth, "full switch debit ledger")
    require((path[-1][0] + old_pole) / (source + first_pole)
            == coefficient_product * switch_product, "terminal height price retained")
    return {"words": words, "itinerary": itinerary, "m": str(source), "H": n,
            "initial": initial_depth, "resets": resets, "terminal": terminal_depth}


def switch_checks():
    families = (("110", "101"), ("1101110", "1110110"),
                ("11110111000", "11110110100"))
    cases = [switched_history(words, itinerary) for words in families
             for itinerary in ([0] * 8, [0, 1] * 8, [0, 0, 1, 1] * 4, [0, 1, 1, 0, 1, 0, 0, 1])]
    expected = ((48, 4, 45, 1), (112, 9, 103, 0), (176, 18, 158, 0))
    for case, witness in zip(cases[1::4], expected):
        require(tuple(case[k] for k in ("H", "initial", "resets", "terminal")) == witness,
                "alternating complete debit table")
    for depth in (19, 37, 73, 91):
        x = 2**depth - 7
        source = (8 * x - 5) // 9
        path = rows(source, 6)
        require((8 * x - 5) % 9 == 0 and path[3][0] == x, "positive switch predecessor")
        require("".join(str(row[0] % 2) for row in path[:-1]) == "110101", "native reset words")
        require((valuation(x + 5, 2), valuation(x + 7, 2),
                 valuation(x + 5, 3), valuation(x + 7, 3)) == (1, depth, 3, 0),
                "unbounded dyadic reset with fixed old ternary reserve")
    poles = [F(1), F(251, 115), F(287, 115), F(5), F(7), F(17), F(2491, 139)]
    source, endpoint = 41218283, 52166891
    path = rows(source, 6)
    require(path[-1][0] == endpoint and path[-1][2] == F(81, 64), "finite multipole endpoint")
    require("".join(str(row[0] % 2) for row in path[:-1]) == "110101", "finite multipole native word")
    clocks = [valuation(s.denominator * source + s.numerator, 2) for s in poles]
    require(clocks == [valuation(s.denominator * endpoint + s.numerator, 2) for s in poles]
            == [2, 2, 4, 4, 1, 2, 2], "all seven pole features repeat")
    require(source % 81 == endpoint % 81 == 56, "finite multipole ternary feature repeats")
    require(path[-1][2] * (source + F(101, 17)) - endpoint == F(101, 17),
            "finite multipole exact real slack repeats")
    return {"finite_histories": cases, "reset_depths": [19, 37, 73, 91],
            "multipole_source": source, "multipole_endpoint": endpoint}


def main():
    result = {"original_interfaces": original_interfaces(),
              "paid_transitions": paid_transitions(), "terminal_entry": terminal_entry(),
              "local_feature_loops": local_feature_loops(), "switched_poles": switch_checks()}
    print(json.dumps(result, indent=2))
