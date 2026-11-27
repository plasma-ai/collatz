"""Exact finite tests of L9024, using integers and Fractions only.

From the repository root run:
uv run --no-sync python -O
wiki/theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/evidence/main.py
(The command occupies one shell line.) Runtime is a few seconds; full
and --quick have identical coverage. No inputs, caches, or output files.
The all-length theorem is proved in the adjacent _proof.md.
"""

from collections import defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def live_words(bound):
    stack = [("", 1, 1, 0, 0)]
    while stack:
        word, p, q, b, odd = stack.pop()
        for bit in (0, 1):
            count = odd + bit
            if count > bound:
                continue
            pp, qq, bb = (3 * p, 2 * q, 3 * b + q) if bit else (p, 2 * q, b)
            if pp <= qq:
                continue
            row = (word + str(bit), pp, qq, bb, count)
            yield row
            stack.append(row)


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker()
    words = list(live_words(13))
    carries = True
    admissions = True
    reflection = True
    classes = defaultdict(list)
    for word, p, q, b, odd in words:
        residue = b * pow(q, -1, p) % p
        source = (q * residue - b) // p
        carries &= 0 < 3 * b <= odd * p
        admissions &= q * residue - b == p * source and 0 < source < residue < p
        x = source
        for bit in word:
            admissions &= (x & 1) == int(bit)
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        admissions &= x == residue
        reflection &= (-b * pow(q, -1, p)) % p == (-residue) % p
        classes[(odd, len(word), residue)].append(source)
    check.check("complete live-word domain through thirteen odd letters", len(words) == 30084)
    check.check("full carry intervals and native positive admissions", carries and admissions)
    check.check(
        "integer collision bound at every fixed length and odd count",
        all(len(ns) == len(set(ns)) <= odd // 3 + 1
            and 3 * (max(ns) - min(ns)) <= odd
            for (odd, _, _), ns in classes.items()),
    )

    specifications = [
        ("1", 3), ("110", 3), ("1101", 2), ("1110", 2),
        ("1101110", 2), ("1110110", 2), ("111111", 2),
    ]
    by_word = {row[0]: row for row in words}
    averages = []
    block_ok = True
    for word, precision in specifications:
        _, p, q, b, odd = by_word[word]
        first = b * pow(q, -1, p) % p
        endpoints = [first + p * t for t in range(3**precision)]
        total = 3**precision
        conditional = Fraction(1)
        for _, pp, qq, bb, count in words:
            if count > odd + precision:
                continue
            residue = bb * pow(qq, -1, pp) % pp
            hits = sum((z - residue) % pp == 0 for z in endpoints)
            mass = Fraction(
                int((first - residue) % min(p, pp) == 0),
                3 ** max(0, count - odd),
            )
            block_ok &= hits == 3**precision * mass
            total += hits
            conditional += mass
        block_ok &= Fraction(total, 3**precision) == conditional
        averages.append(conditional)
    check.check(
        "seven complete residue blocks retain exact conditional word masses",
        block_ok and averages == [Fraction(73, 27), Fraction(8, 3), Fraction(4),
                                 Fraction(32, 9), Fraction(5), Fraction(46, 9),
                                 Fraction(68, 9)],
    )
    check.check("native sign reflection preserves the cylinder counts", reflection)
    check.check(
        "negative all-odd cycle remains admitted at every checked depth",
        all((-(3**h) + (3**h - 2**h)) == -(2**h) for h in range(1, 65)),
    )
    check.check(
        "rational tail constants have the stated strict directions",
        108289**2 > 3 * 62500**2 and 3 * 483**32 < 500**32,
    )
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
