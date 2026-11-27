"""Source-conditioned parse first test: long 2-run then short-run excursions.

For fixed one-run length 2, a positive cyclic word must have a 2-run >=3;
the global minimum also lies after such a run. Test a common H on macros
beginning at a long run and swallowing all a=1,2 blocks until the next long
run. A positive result at finite depth is not a universal supplier.
"""

from storage import output_path
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
from finite_cover import carry, det, valuation2


def decode(c, n, A):
    if c <= 0 or c % 2 == 0 or n < 1 or (A < n):
        return None
    out = []
    while n > 1:
        d = c - 3 ** (n - 1)
        if d <= 0:
            return None
        e = valuation2(d)
        if not 1 <= e <= A - n + 1:
            return None
        out.append(e)
        c = d // 2**e
        n -= 1
        A -= e
    return tuple(out + [A]) if c == 1 and A >= 1 else None


def main():
    rows = []
    for lam, mu in [(Q(73, 216), Q(-161, 216)), (Q(115, 324), Q(-119, 324))]:
        summaries = []
        failures = []
        for k in range(7):
            accepted = total = 0
            for long in range(3, 9):
                for shorts in product((1, 2), repeat=k):
                    w = (2,) * long + (1, 1)
                    for a in shorts:
                        w += (2,) * a + (1, 1)
                    cc = lam * carry(w) + mu * det(w)
                    v = decode(int(cc), len(w), sum(w)) if cc.denominator == 1 else None
                    total += 1
                    if v is not None:
                        accepted += 1
                        if not (
                            carry(v) == cc and len(v) == len(w) and (sum(v) == sum(w))
                        ):
                            raise RuntimeError(
                                'Requirement failed: carry(v) == cc and len(v) == len(w) and (sum(v) == sum(w))'
                            )
                    elif len(failures) < 12:
                        failures.append(
                            dict(
                                long=long,
                                shorts=list(shorts),
                                word=list(w),
                                carry=str(cc),
                            )
                        )
            summaries.append(dict(short_count=k, total=total, accepted=accepted))
        rows.append(dict(H=[str(lam), str(mu)], summaries=summaries, failures=failures))
    output_path('macro_repair.json').write_text(json.dumps(rows, indent=2) + '\n')
    for row in rows:
        print(json.dumps(row))
    return rows


if __name__ == '__main__':
    main()
