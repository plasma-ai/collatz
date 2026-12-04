"""Two slope repairs, the fixed-map all-tail cutoff, and control word tests."""

from fractions import Fraction as F

from .checks import require
from .constructors import decode, model
from .families import A, C, U
from .words import affine, numerator


def verify_family(a, b, d, words, es):
    for e, v in words.items():
        Q = 2 ** (12 + e)
        require(
            numerator(v) == F(a * C + b * (Q - A), d),
            "numerator(v) == F(a * C + b * (Q - A), d)",
        )
        require(
            len(v) == 12 + e and v.count("1") == 9,
            "len(v) == 12 + e and v.count('1') == 9",
        )
        _, _, ph = affine(v)
        require(
            (a * 1115 + b) % d == 0 and 4096 % d == 0,
            "(a * 1115 + b) % d == 0 and 4096 % d == 0",
        )
        require(a * 1115 + b > 0, "a * 1115 + b > 0")
        for av, bv in ph:
            da = F(6561, 1024) - av * F(a, d)
            db = F(10181, 1024) - av * F(b, d) - bv
            require(da > 0 and da * 1115 + db > 0, "da > 0 and da * 1115 + db > 0")
    row = model(es, a, b, d)
    require(row is not None and row["descent"], "row is not None and row['descent']")
    require(F(row["target_min"]) > 0, "F(row['target_min']) > 0")
    return row


def check_decode_cutoff():
    prefix = "101110101011001"
    require(
        len(prefix) == 15 and prefix.count("1") == 9,
        "len(prefix) == 15 and prefix.count('1') == 9",
    )
    require(numerator(prefix) == 36101 + 2**15, "numerator(prefix) == 36101 + 2 ** 15")
    for e in (1, 4, 5, 6, 7, 8, 9, 20):
        S = 36101 + 39 * 2 ** (7 + e)
        require(decode(S, 12 + e, 9) is None, "decode(S, 12 + e, 9) is None")
    for e in (0, 2, 3):
        require(
            decode(36101 + 39 * 2 ** (7 + e), 12 + e, 9) is not None,
            "decode(36101 + 39 * 2 ** (7 + e), 12 + e, 9) is not None",
        )


def check_controls():
    controls = {
        "terminal": "10",
        "rational_19_over_5": "11100",
        "rational_5_over_7": "1100",
        "3minus1_5": "110",
        "3minus1_17": "11110111000",
        "5plus1_13": "1110000",
        "5plus1_17": "1100100",
    }
    for name, w in controls.items():
        repeated = w * (len(U) // len(w) + 3)
        require(U not in repeated, "U not in repeated")
    return controls
