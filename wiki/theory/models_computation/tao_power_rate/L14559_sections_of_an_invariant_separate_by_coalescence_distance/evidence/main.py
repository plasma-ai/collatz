"""Check the reduction of section words and test the statement on 3x-1.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/evidence/main.py
Allow one minute; --quick takes a few seconds. Integer arithmetic, and
seeded random runs for the printed comparison only.

Checks for the map 3x+1 (shortcut T(2x)=x, T(2x+1)=3x+2):

- for every slope A = 2^i 3^j with i + j <= 4 and every offset
  0 <= s < A, the reduction of clause (c) takes i steps and ends at a
  slope 3^k, j <= k <= i + j, with an offset in range, and T^i(A n + s)
  equals the reduced form at every 1 <= n <= 40. This is the exact
  identity behind the reduction.

Checks for the control map 3x-1 (x/2 on even x, (3x-1)/2 on odd x), which
has the three known cycles through 1, 5 and 17. The theorem is not
proved for this map; the checks test its transported clause (c) where a
nonconstant invariant exists:

- every start through N reaches one of the three cycles, by complete
  trajectories; no label is guessed. N = 2^21, or 2^16 with --quick;
- for the cycle label and for each of the three basin indicators, the
  40 functions n -> f(3^j n + s), j <= 3, 0 <= s < 3^j, are pairwise
  different on 1 <= n <= 1024;
- section words through depth 3 with equal reduced pairs agree on
  1 <= n <= 64, and words with different reduced pairs differ on
  1 <= n <= 1024, for the cycle label.

For eleven pairs n, 3^a n+I put H = floor((N-I)/3^a). The program
prints the fraction of n in (H/2, H] with unequal labels. It also
estimates fair failure at round(log_2(N)/gamma) by a seeded run
with intercept -I for the plus map. Each ratio uses the first pair
in its column as the reference. No check reads these observations.
"""

from __future__ import annotations

import math
import random

from tools import Checker, evidence_parser

GAMMA = 1 - math.log2(3) / 2
# pairs (degree, intercept) of the second map; the first map is the identity
PAIRS: tuple[tuple[int, int], ...] = (
    (0, 1),
    (0, 2),
    (0, 3),
    (0, 4),
    (0, 5),
    (0, 6),
    (0, 9),
    (0, 27),
    (1, 0),
    (1, 1),
    (1, 2),
)


def step(x: int, sign: int) -> int:
    """Apply the shortcut map of 3x + sign."""
    return x // 2 if x % 2 == 0 else (3 * x + sign) // 2


def reduce_word(slope: int, offset: int, sign: int) -> tuple[int, int, int]:
    """Reduce a section word; return the reduced pair and the number of steps."""
    steps = 0
    while slope % 2 == 0:
        if offset % 2 == 0:
            slope, offset = slope // 2, offset // 2
        else:
            slope, offset = 3 * slope // 2, (3 * offset + sign) // 2
        steps += 1
    return (slope, offset, steps)


def check_reduction(chk: Checker) -> None:
    """Check the reduction of clause (c) for the map 3x+1."""
    shape = True
    exact = True
    words = 0
    for i in range(5):
        for j in range(5 - i):
            slope = 2**i * 3**j
            for offset in range(slope):
                words += 1
                top, low, steps = reduce_word(slope, offset, 1)
                powers = [3**k for k in range(j, i + j + 1)]
                shape = shape and top in powers and 0 <= low < top and steps == i
                for n in range(1, 41):
                    x = slope * n + offset
                    for _ in range(steps):
                        x = step(x, 1)
                    exact = exact and x == top * n + low
    # the slopes with i + j = 0, ..., 4 sum to 1 + 5 + 19 + 65 + 211
    chk.check('slopes 2^i 3^j with i + j <= 4 give 301 words', words == 301)
    chk.check(
        'each word reduces in i steps to a power of three, offset in range', shape
    )
    chk.check('T^i(A n + s) equals the reduced form for 1 <= n <= 40', exact)


def control_labels(limit: int) -> bytearray:
    """Label every start through limit by its cycle under 3x-1, or fail."""
    labels = bytearray(limit + 1)
    labels[1], labels[5], labels[17] = 1, 2, 3
    for n in range(2, limit + 1):
        if labels[n]:
            continue
        x = n
        steps = 0
        while x >= n:
            x = step(x, -1)
            steps += 1
            if steps > 10_000:
                raise ValueError(f'Unresolved trajectory from {n}; no label assigned')
        labels[n] = labels[x]
    return labels


def label_of(x: int, labels: bytearray) -> int:
    """Return the cycle label of x, following its path into the table."""
    steps = 0
    while x >= len(labels):
        x = step(x, -1)
        steps += 1
        if steps > 10_000:
            raise ValueError('Unresolved trajectory; no label assigned')
    return labels[x]


def check_control(chk: Checker, labels: bytearray) -> None:
    """Check the transported clause (c) on the three basins of 3x-1."""
    limit = len(labels) - 1
    chk.check(
        f'every start through {limit} reaches the cycle of 1, 5 or 17',
        all(labels[n] in (1, 2, 3) for n in range(1, limit + 1)),
    )
    span = range(1, 1025)
    forms = [(3**j, s) for j in range(4) for s in range(3**j)]
    chk.check('levels 0 to 3 give 40 labels', len(forms) == 40)
    rows = {
        form: [label_of(form[0] * n + form[1], labels) for n in span] for form in forms
    }
    chk.check(
        'the 40 sections of the cycle label are pairwise different',
        len({tuple(row) for row in rows.values()}) == 40,
    )
    for basin in (1, 2, 3):
        boolean = {tuple(value == basin for value in row) for row in rows.values()}
        chk.check(
            f'the 40 sections of the indicator of basin {basin} are pairwise different',
            len(boolean) == 40,
        )
    # section words through depth 3: equal reduced pairs agree, others differ
    agree = True
    differ = True
    reduced: dict[tuple[int, int], tuple[int, int]] = {}
    for i in range(4):
        for j in range(4 - i):
            slope = 2**i * 3**j
            for offset in range(slope):
                top, low, _ = reduce_word(slope, offset, -1)
                reduced[(slope, offset)] = (top, low)
                agree = agree and all(
                    label_of(slope * n + offset, labels) == rows[(top, low)][n - 1]
                    for n in range(1, 65)
                )
    values = sorted(set(reduced.values()))
    for index, first in enumerate(values):
        for second in values[index + 1 :]:
            differ = differ and rows[first] != rows[second]
    chk.check('words with equal reduced pairs agree on 1 <= n <= 64', agree)
    chk.check('words with different reduced pairs differ on 1 <= n <= 1024', differ)


def fair_failure(pair: tuple[int, int], steps: int, runs: int, seed: int) -> float:
    """Estimate the fair probability that a pair has not coalesced after steps."""
    rng = random.Random(seed)
    alive = 0
    for _ in range(runs):
        gap, beta = pair
        power = 3**gap
        for _ in range(steps):
            if gap == 0 and beta == 0:
                break
            low = rng.getrandbits(1)
            high = low ^ (beta & 1)
            if high == low:
                beta = (3 * beta + 1 - power) // 2 if low else beta // 2
            elif high == 1:
                beta = (3 * beta + 1) // 2
                gap += 1
                power *= 3
            elif gap == 0:
                beta = (1 - 3 * beta) // 2
                gap = 1
                power = 3
            else:
                power //= 3
                gap -= 1
                beta = (beta - power) // 2
        alive += not (gap == 0 and beta == 0)
    return alive / runs


def observe(labels: bytearray, quick: bool) -> None:
    """Print control disagreement proportions beside fair failure estimates."""
    limit = len(labels) - 1
    counts = [sum(1 for n in range(1, limit + 1) if labels[n] == k) for k in (1, 2, 3)]
    deficit = 1 - sum((c / limit) ** 2 for c in counts)
    date = round(math.log2(limit) / GAMMA)
    runs = 2000 if quick else 20000
    print(
        f'  basin proportions through {limit}: {[round(c / limit, 4) for c in counts]}'
    )
    print(f'  one minus the sum of their squares: {deficit:.4f}')
    print(f'  observations at fair date {date} from {runs} seeded runs (no check):')
    base_control = base_fair = 0.0
    for index, (degree, intercept) in enumerate(PAIRS):
        top = (limit - intercept) // 3**degree
        differ = sum(
            1
            for n in range(top // 2 + 1, top + 1)
            if labels[n] != labels[3**degree * n + intercept]
        )
        control = differ / (top - top // 2)
        # negation carries 3x-1 to 3x+1 and the intercept to its negative
        fair = fair_failure((degree, -intercept), date, runs, 20261224 + index)
        if index == 0:
            base_control, base_fair = control, fair
        print(
            f'    n and 3^{degree} n + {intercept}: control {control:.4f}'
            f' (ratio {control / base_control:.3f}), fair {fair:.4f}'
            f' (ratio {fair / base_fair:.3f})'
        )


def main() -> int:
    """Run the checks, then print the comparison on the control map."""
    args = evidence_parser(__doc__ or 'Check sections on a control map.').parse_args()
    chk = Checker()
    check_reduction(chk)
    labels = control_labels(2**16 if args.quick else 2**21)
    check_control(chk, labels)
    observe(labels, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
