"""Finite checks for the all-parameter arithmetic arguments and their witnesses."""

from fractions import Fraction
import json
from pathlib import Path

from .model import (
    affine, canonical, capture, endpoint, gadget, guarded_unit, native_word,
    need, rational_entry, replay, valuation,
)

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "native_words.json"


def algebra_and_residues():
    count = 0
    for evens in range(2, 22, 2):
        correction = (2**(evens + 2) - 1) // 3
        for odds in range(9):
            actual, alternate = gadget(evens, odds)
            length, p, b = affine(actual)
            lv, pv, bv = affine(alternate)
            need((lv, pv) == (length, p + 1), "gadget length and odd excess")
            need(b - bv == -3**p * correction, "positive gadget identity")
            need(affine(actual, 3, -1)[2] - affine(alternate, 3, -1)[2]
                 == 3**p * correction, "negative-sign gadget identity")
            expected = 5**odds * (-4 * 2**(evens + 1) - 7) - 2**(evens + odds + 2)
            need(affine(actual, 5)[2] - affine(alternate, 5)[2] == expected,
                 "multiplier-five noncancellation")
            count += 3
    for exponent in range(1, 8):
        modulus = 3**exponent
        residues = {((pow(4, k + 1, 3 * modulus) - 1) // 3) % modulus
                    for k in range(modulus)}
        need(len(residues) == modulus, "ternary parameter permutation")
    for k in range(1, 45):
        for ell in range(k):
            difference = (4**(k + 1) - 4**(ell + 1)) // 3
            need(valuation(difference, 3) == valuation(k - ell, 3),
                 "exact parameter difference valuation")
    return f"{count} control identities; moduli 3 through 2187; 990 difference valuations"


def native_compositions():
    data = json.loads(ASSETS.read_text())
    for row in data["double_repairs"]:
        reserve, evens, unit = row["i"], row["a"], row["w"]
        first, first_alt = gadget(2, 1)
        second, second_alt = gadget(evens, 1)
        prefix = "EO" + first
        actual, alternate = prefix + second, "EO" + first_alt + second_alt
        need((actual, alternate) == (row["W"], row["V"]), "retained literal repair words")
        need(affine(prefix) == (8, 3, 291), "two-edit actual prefix")
        correction = (2**(evens + 2) - 1) // 3
        total = 1284 + 256 * correction
        lower = total // 3**(reserve + 3)
        need(unit == guarded_unit(reserve, actual, lower), "regenerated original source")
        rank = 2**reserve * unit
        need(capture(rank, actual, "EO" + first_alt + second) is None,
             "first isolated edit is nonintegral")
        need(capture(rank, actual, prefix + second_alt) is None,
             "second isolated edit is nonintegral")
        # Check the precise failure, not only the decoder's None result.
        _, p, b = affine(actual)
        for lone in ("EO" + first_alt + second, prefix + second_alt):
            _, q, bv = affine(lone)
            need((3**p * endpoint(rank) + b - bv) % 3**q != 0,
                 "isolated source fails its ternary denominator")
        result = capture(rank, actual, alternate)
        need(result is not None, "composed source is native")
        payer, shift = result
        need(4 * payer < rank, "composed rank below one quarter")
        need(shift == (3**(reserve + 3) * unit - total) // 3**5,
             "two-edit input offset")
        values = replay(endpoint(rank), actual)
        cut = values[8 + evens + 1]
        need(cut % 2 == 0 and canonical(cut) < rank, "earlier forward payment")
        need(cut == 1 + Fraction(3**(reserve + 4) * unit + 361, 2**(evens + 9)),
             "two-edit forward cut formula")
        need(2**(evens + 9) == (3 * total - 3596) // 2,
             "two-edit cost denominator")
    for reserve in range(2, 10):
        actual = "EOE" + gadget(2, 5)[0]
        alternate = "EOE" + gadget(2, 5)[1]
        unit = guarded_unit(reserve, actual)
        rank = 2**reserve * unit
        result = capture(rank, actual, alternate)
        need(result is not None, "short-family native endpoint")
        need((result[0] < rank) == (reserve in (2, 3)), "short-family exact rank verdict")
    return "two nonintegral-to-native repairs at a=1264; eight short-family rank checks"


def single_cost():
    data = json.loads(ASSETS.read_text())
    for row in data["single_cost"]:
        reserve, evens, unit = row["i"], row["a"], row["w"]
        actual, alternate = ("E" + word for word in gadget(evens, 1))
        need((actual, alternate) == (row["W"], row["V"]), "retained cost words")
        correction = (2**(evens + 2) - 1) // 3
        offset = 2 + 2 * correction
        need(unit == guarded_unit(reserve, actual, offset // 3**reserve),
             "regenerated single-gadget original")
        rank = 2**reserve * unit
        result = capture(rank, actual, alternate)
        need(result is not None and result[0] < rank, "nonvacuous endpoint payment")
        need(valuation(offset, 3) == reserve - 1, "single-gadget reserve valuation")
        values = replay(endpoint(rank), actual, product_check=True)
        cut = values[evens + 2]
        h = 3**(reserve - 2)
        need(offset > h and 4 <= h and cut % 2 == 0 and cut < rank,
             "small-offset forward cost implication")
        need(cut == 1 + Fraction(3**(reserve + 1) * unit - 1, 2**(evens + 2)),
             "single-gadget cut identity")
        need(2**(evens + 2) == (3 * offset - 4) // 2,
             "single-gadget denominator identity")
    for rank in range(2, 151):
        for evens in range(rank):
            need(Fraction(rank + 1, rank)**evens <= Fraction(rank, rank - evens),
                 "finite binomial majorant")
    return "three native witnesses i=6,7,8; product identities; 11324 binomial comparisons"


def frozen_prefixes():
    count = 0
    for evens in range(2, 62, 2):
        for odds in range(31):
            actual, alternate = gadget(evens, odds)
            for prefix in ("E", "EO", "EOE", "EOO"):
                length, _, c0 = affine(prefix + actual)
                _, _, c1 = affine(prefix + alternate)
                if prefix in ("E", "EO"):
                    need(c1 * pow(c0, -1, 8) % 8 == (5 if prefix == "E" else 7),
                         "first-block constant ratio")
                else:
                    before = affine(prefix)[2]
                    rhs = 3**odds * (3 * before + 2**(evens + 4) - 7)
                    rhs += 3 * 2**(evens + odds + 2)
                    need(3 * c1 - c0 == 8 * rhs, "quarter-block exact numerator")
                    expected = 4 if prefix == "EOE" else 5
                    need(valuation(3 * c1 - c0, 2) == expected < length,
                         "quarter-block valuation obstruction")
                count += 1
    actual = "EOEEEOEOOOEEEEOEEEOOEOEEEEEO"
    alternate = "EOEOOEOEEEOOEEEOEOEEOOEEOOEE"
    length, p, b = affine(actual)
    other_length, q, other_b = affine(alternate)
    j = next(j for j, pair in enumerate(zip(actual, alternate, strict=True)) if pair[0] != pair[1])
    need((length, other_length, b, other_b, q - p, j) == (28, 28, 422849469, 422849469, 2, 3),
         "overlap pair escapes frozen positive-gadget architecture")
    need((3**(q - p) - 1) % 2**j == 0 and actual[j] == "E",
         "overlap shared-prefix feasibility")
    return f"{count} complete-prefix checks and the literal overlapping quarter pair"


def rational_shadows():
    inputs = {(unit, reserve) for unit in (1, 5, 7, 11, 25, 28223)
              for reserve in range(1, 61)}
    inputs.update((1, reserve) for reserve in range(1, 301))
    for unit, reserve in sorted(inputs):
        integer, word = rational_entry(unit, reserve)
        need(integer > 0 and word.count("O") == reserve, "exact integer-entry O count")
    integer, word = rational_entry(1, 2)
    need((integer, word) == (2, "EEEOO"), "one ninth entry and clock")
    need(replay(27, "EOEEOEE") == [27, 14, 21, 11, 6, 9, 5, 3],
         "rank-eight endpoint phase")
    need(replay(2, "O")[-1] == 3 and replay(3, "EO")[-1] == 3,
         "opposite terminal two-cycle phases")
    integer, word = rational_entry(1, 12)
    need(integer == 11 and len(word) == 23, "twelfth-denominator integer entry")
    need(replay(11, "EOEE")[-1] == 3, "twelfth-denominator phase fixture")
    need(rational_entry(1, 1)[0] == 1, "integer entry may be physical zero")
    return f"{len(inputs)} exact rational entries and three phase/domain fixtures"


def suffix_cuts_and_controls():
    for rank, prefix_length, evens, odds, expected in (
        (224, 2, 1, 6, 160), (896, 6, 1, 4, 808), (928, 2, 3, 5, 496),
        (18560, 1, 2, 2, 26426),
    ):
        tail, alternate_tail = gadget(evens, odds)
        actual = native_word(endpoint(rank), prefix_length + len(tail))
        need(actual[prefix_length:] == tail, "actual cut gadget")
        alternate = actual[:prefix_length] + alternate_tail
        target = replay(endpoint(rank), actual)[-1]
        cut, reversed_letters = target, []
        for letter in reversed(alternate):
            if letter == "O" and cut % 3:
                break
            cut = 2 * cut // 3 if letter == "O" else 2 * cut - 1
            need(cut > 1, "positive legal inverse cut")
            reversed_letters.append(letter)
        suffix = "".join(reversed(reversed_letters))
        need(replay(cut, suffix)[-1] == target, "legal suffix literal merger")
        physical = cut - 1
        physical //= 2**valuation(physical, 2)
        need(canonical(physical + 1) == expected, "full normalized cut rank")
    for multiplier, sign, start, period, modulus in (
        (3, -1, 9, 3, 1), (3, -1, 81, 11, 1),
        (5, 1, 625, 7, 3), (5, 1, 325, 7, 3),
    ):
        word = native_word(start, period, multiplier, sign)
        need(replay(start, word, multiplier, sign, modulus)[-1] == start,
             "native control cycle survives")
    return "four legal-cut ranks and all four native control cycles; no minimum-clock claim"
