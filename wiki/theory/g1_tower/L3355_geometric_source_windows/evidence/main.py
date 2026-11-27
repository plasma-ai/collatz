"""Full-source windows and resolved matched-future pairs.

Exact integer/rational arithmetic. The full check covers five formal words,
30 random short brute-force comparisons, boundary/tie controls, 90 actual
window vectors and 9600 periodic-pair identities. A few seconds. --quick
omits the five large formal pair audits. The all-order claims use the proof.
Shared implementation: L3356's evidence/util, with L3353's retained core.
"""

from pathlib import Path
import sys

sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[2]
        / 'L3356_short_contact_primitive_witness/evidence/util'
    ),
)
from checks import CHECKER, check
from tools import evidence_parser
import random
from identities import check_windows, periodic_identity
from pairs import exhaustive, brute
from words import critical_codes, critical_entropic, values


def main():
    args = evidence_parser(__doc__).parse_args()
    windows = [
        check_windows(*v)
        for v in ((27, 3, 1), (54, 3, 1), (97, 3, 1), (7, 5, 1), (17, 3, -1))
    ]
    check(sum(x['window_vectors'] for x in windows) == 90, '90 actual window vectors')
    check(periodic_identity() == 9600, '9600 periodic comparisons reduce to pairs')
    rng = random.Random(7355)
    samples = [
        ([rng.randrange(2) for _ in range(n)], 2**30 - 1, n - 5)
        for n in (20, 40, 90)
        for _ in range(10)
    ]
    samples += [
        ([1] * 30, 1, 29),
        ([0] * 30, 2**15, 29),
        ([1, 0] * 20, 1, 39),
        ([1, 1, 0] * 15, 5, 44),
    ]
    for word, x, horizon in samples:
        nums = values(word, x)
        fast, _ = exhaustive(word, nums, horizon)
        slow = brute(word, nums, horizon)
        check(
            (None if fast is None else fast[0]) == (None if slow is None else slow[0]),
            'suffix audit equals brute minimum margin',
        )
    if not args.quick:
        cases = [
            ('coded1', critical_codes(9000, 1), 9378, -24, (2656, 2900, 167)),
            ('coded2', critical_codes(9000, 2), 9006, -8, (829, 1008, 111)),
            ('entropic1', critical_entropic(14000, 1), 14463, 4, (497, 662, 88)),
            ('entropic2', critical_entropic(14000, 2), 14420, 1, (978, 1163, 105)),
            ('entropic3', critical_entropic(30000, 3), 30477, 1, (1317, 1509, 124)),
        ]
        from pairs import common

        for label, (word, _), T, margin, (u, v, p) in cases:
            check(len(word) == T, label + ' full completed-stage horizon')
            nums = values(word, 2**89 - 1)
            result, _ = exhaustive(word, nums, T - 600)
            check(result[0] == margin, label + ' exact full resolved-pair minimum')
            check(common(word, u, v) == p, label + ' named witness common future')
            delta = abs((nums[u] << (T - u)) - (nums[v] << (T - v)))
            check(
                delta.bit_length() - 1 - T - p == margin,
                label + ' named witness margin',
            )
    print(
        'Window identities and finite matched-future scope checked; no H1 size estimate.'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
