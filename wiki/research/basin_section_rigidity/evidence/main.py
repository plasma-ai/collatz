"""Exact finite section and basin-control diagnostics.

From the repository root, run this file with uv run --no-sync python.
The full check normalizes every joint section word through depth three,
checks the explicit 64-index Boolean model, certifies twenty control
witnesses by complete finite trajectories, and checks the stated pair
fixtures and long-odd-run family through horizon twenty. For the page on
the harmonic criterion it checks, below 2^16, the two paths of the
compression, the odd parents of every even number, the bounds for the
weight, the two cases of an even parent, and the label of the target 13
with its one exception and the sums of its losses on dyadic blocks.
Integer and rational arithmetic only; no unknown trajectory is labeled
zero. Runtime is small. The finite checks do not prove any infinite
section-rank, descent or summability claim.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def step(n: int, a: int = 3, c: int = 1) -> int:
    """Apply one exact affine shortcut step."""
    return n // 2 if n % 2 == 0 else (a * n + c) // 2


def orbit(n: int, a: int, c: int, cap: int = 1000) -> tuple[list[int], int]:
    """Return a complete orbit prefix and cycle minimum or fail explicitly."""
    values = []
    seen = {}
    while n not in seen:
        if len(values) >= cap or n.bit_length() > 256:
            raise ValueError('Unresolved trajectory; no basin label assigned')
        seen[n] = len(values)
        values.append(n)
        n = step(n, a, c)
    return (values, min(values[seen[n] :]))


def normal_form(a: int, s: int) -> tuple[int, int]:
    """Normalize a joint affine section by exact shortcut identities."""
    while a % 2 == 0:
        if s % 2 == 0:
            a, s = (a // 2, s // 2)
        else:
            a, s = (3 * a // 2, (3 * s + 1) // 2)
    return (a, s)


def pair_event(left: list[int], right: list[int], start: int) -> bool:
    """Detect a common point or a lower adjacent cross-orbit pair."""
    return any(
        x == y or (abs(x - y) == 1 and min(x, y) < start) for x in left for y in right
    )


def valuation(n: int, p: int) -> int:
    """Return the exponent of p in the positive integer n."""
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def check_harmonic(checker: Checker, bits: int = 16) -> None:
    """Check the finite identities of the page on the harmonic criterion."""
    limit = 1 << bits
    parents: dict[int, list[int]] = {}
    good = True
    for n in range(1, limit, 2):
        r = valuation(n + 1, 2)
        m = 3**r * (n + 1) // 2**r - 1
        x, y = (n, 2 * n + 1)
        for _ in range(r):
            good = good and x % 2 == 1 and (y % 2 == 1)
            x, y = (step(x), step(y))
        good = good and y % 2 == 1 and (x == m) and (m % 2 == 0)
        good = good and step(y) == 3 * m + 2 == step(2 * m + 1)
        parents.setdefault(m, []).append(n)
    checker.check(
        f'odd n below 2^{bits}: r odd letters lead from n to m = 3^r (n+1)/2^r - 1,'
        ' and r + 1 from 2n + 1 to 3m + 2 = T(2m + 1)',
        good,
    )
    good = True
    for m, found in parents.items():
        fibre = [2**r * (m + 1) // 3**r - 1 for r in range(1, valuation(m + 1, 3) + 1)]
        good = good and all(valuation(n + 1, 2) == r for r, n in enumerate(fibre, 1))
        good = good and found == sorted(n for n in fibre if n < limit)
    checker.check(
        'the odd parents of each even m are exactly 2^r (m+1)/3^r - 1, 1 <= r <= v_3(m+1)',
        good,
    )
    good = True
    for m in range(2, 1 << 12, 2):
        v = valuation(m + 1, 3)
        weight = Fraction(1, m) + sum(
            Fraction(1, 2**r * (m + 1) // 3**r - 1) for r in range(1, v + 1)
        )
        base = Fraction(3, 2) ** v / (m + 1)
        good = good and base <= weight <= 6 * base
    checker.check(
        'even m below 2^12: the weight W(m) is between (3/2)^v/(m+1) and six times that',
        good,
    )
    checker.check(
        f'below 2^{bits}: T^3(4w + 1) = T(w) for odd w, and T^2(8j + 1) = 6j + 1',
        all(step(step(step(4 * w + 1))) == step(w) for w in range(1, limit, 2))
        and all(step(step(8 * j + 1)) == 6 * j + 1 for j in range(1, limit)),
    )
    label: dict[int, int] = {1: 1, 2: 1, 13: 0}
    for start in range(1, 3 * limit + 3):
        trail, x = ([], start)
        while x not in label:
            trail.append(x)
            x = step(x)
        for y in trail:
            label[y] = label[x]
    exceptions = [n for n in range(1, limit) if label[2 * n + 1] != label[3 * n + 2]]
    checker.check(
        f'the label B of the target 13 below 2^{bits}: B(2n) = B(n) always, and'
        f' B(2n + 1) = B(3n + 2) except at n = {exceptions}',
        all(label[2 * n] == label[n] for n in range(1, limit)) and exceptions == [6],
    )
    losses, sums, signed = ([], [], Fraction(0))
    for h in range(8, bits):
        block = range(1 << h, 1 << (h + 1))
        lost = [n for n in block if label[n] == 1 and label[2 * n + 1] == 0]
        gained = [n for n in block if label[n] == 0 and label[2 * n + 1] == 1]
        losses.append(len(lost))
        sums.append(sum(Fraction(1, n) for n in lost))
        signed += sums[-1] - sum(Fraction(1, n) for n in gained)
    checker.check(
        f'the losses of B on [2^h, 2^(h+1)), h = 8..{bits - 1}, number {losses}; the sum'
        f' of 1/n over them is {[round(float(x), 3) for x in sums]}; losses less gains'
        f' sum to {float(signed):.3f}',
        losses == [36, 67, 122, 260, 488, 915, 1768, 3381]
        and all(Fraction(7, 100) < x < Fraction(1, 10) + Fraction(1, 1000) for x in sums)
        and abs(signed) < 1,
    )


def main() -> int:
    """Run the complete finite evidence and return its failure status."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    ops = ((2, 0), (2, 1), (3, 0), (3, 1), (3, 2))
    representatives = {(1, 0)}
    words = 0
    repeats = 0
    for depth in range(1, 4):
        for word in product(ops, repeat=depth):
            a, s = (1, 0)
            for m, r in word:
                a, s = (a * m, a * r + s)
            state = normal_form(a, s)
            repeats += state in representatives
            representatives.add(state)
            words += 1
    expected = {(3**j, r) for j in range(4) for r in range(3**j)}
    checker.check(
        'all joint words through depth three',
        words == 155 and repeats == 116 and (representatives == expected),
    )
    support = {15, 23, 30, 35, 46, 53, 60}
    checker.check(
        'finite Boolean model preserves every retained shortcut edge',
        1 not in support
        and all(
            (x in support) == (step(x) in support)
            for x in range(1, 65)
            if step(x) <= 64
        ),
    )
    checker.check(
        'finite model violates unit equality at n=7',
        22 not in support and 23 in support,
    )
    comparisons = (
        (lambda n: 3 * n + 1, lambda n: 3 * n + 2),
        (lambda n: 3 * n, lambda n: n),
        (lambda n: 3 * n, lambda n: 3 * n + 1),
        (lambda n: 2 * n + 1, lambda n: n),
        (lambda n: 2 * n + 1, lambda n: 3 * n + 2),
    )
    controls = (
        (3, -1, 5, (1, 3, 2, 2, 1)),
        (3, -1, 17, (5, 7, 7, 8, 5)),
        (5, 1, 13, (1, 5, 4, 2, 1)),
        (5, 1, 17, (5, 17, 11, 8, 8)),
    )
    for a, c, target, witnesses in controls:
        _, root_cycle = orbit(1, a, c)
        _, target_cycle = orbit(target, a, c)
        checker.check(
            f'control {a},{c},{target} has nonzero basin and zero at 1',
            root_cycle != target and target_cycle == target,
        )
        for number, ((p, q), n) in enumerate(zip(comparisons, witnesses)):
            _, left_cycle = orbit(p(n), a, c)
            _, right_cycle = orbit(q(n), a, c)
            checker.check(
                f'control {a},{c},{target}, identity {number}, n={n}',
                (left_cycle == target) != (right_cycle == target),
            )
    for a, c, n in ((3, -1, 4), (3, -1, 16), (5, 1, 12), (5, 1, 16)):
        left, _ = orbit(n, a, c)
        right, _ = orbit(n + 1, a, c)
        checker.check(
            f'complete control pair has no lower-pair event {a},{c},{n}',
            not pair_event(left, right, n),
        )
    left, lc = orbit(6, 3, -1)
    right, rc = orbit(7, 3, -1)
    checker.check(
        'minus discordant pair still descends at time two',
        left[2] == 4 and right[2] == 5 and (lc != rc),
    )
    for n, expected_tau, expected_sigma in ((3, 1, 4), (27, 5, 59)):
        left = [n]
        right = [n + 1]
        for _ in range(60):
            left.append(step(left[-1]))
            right.append(step(right[-1]))
        tau = next(
            (t for t in range(61) if pair_event(left[: t + 1], right[: t + 1], n)), None
        )
        sigma = next((t for t in range(1, 61) if left[t] < n), None)
        checker.check(
            f'pair certificate and ordinary descent at {n}',
            tau == expected_tau and sigma == expected_sigma,
        )
    for horizon in range(1, 21):
        k = horizon + 2
        n = 2**k - 1
        left = [3**t * 2 ** (k - t) - 1 for t in range(horizon + 1)]
        right = [2 ** (k - t) for t in range(horizon + 1)]
        checker.check(
            f'long odd-run obstruction at horizon {horizon}',
            all(
                step(left[t]) == left[t + 1] and step(right[t]) == right[t + 1]
                for t in range(horizon)
            )
            and (not pair_event(left, right, n)),
        )
    check_harmonic(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
