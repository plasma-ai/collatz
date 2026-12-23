"""Check the two necessary size inequalities in L10769.

Run from the repository root with the shared tools harness.
    uv run --no-sync python wiki/theory/g1_tower/L10769_single_drop_unit_toll_obstruction/evidence/main.py

The full check takes about two seconds with Python integers and no data files.
It tests 2 <= d <= 255 and 1 <= t <= 255. The reduction to these pairs
for positive excess and the constant case are proved on the proof page.
"""

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    pairs = 0
    first_count = 0
    survivors = []
    for d in range(2, 256):
        q = 3**d
        power = 1
        for t in range(1, 256):
            previous = power
            power *= q
            top = 1 << power.bit_length()
            delta = top - power
            pairs += 1
            fits_excess_bound = (delta << t) < top
            fits_sum_bound = delta <= t * previous
            first_count += fits_excess_bound
            if fits_excess_bound and fits_sum_bound:
                survivors.append((d, t))

    checker.check('64,770 depth and period pairs', pairs == 64_770, str(pairs))
    checker.check('456 pass the first inequality', first_count == 456, str(first_count))
    checker.check('No pair passes both inequalities', not survivors, str(survivors))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
