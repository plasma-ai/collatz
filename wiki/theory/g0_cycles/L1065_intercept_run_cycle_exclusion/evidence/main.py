"""Exact finite proof remainder and literal-word checks for L1065.

The infinite tail is proved on the owning page using L328's qualified
published estimate. Exhausts all 4,347,724 pairs in the 305 remaining
coprime first-positive cells. Also checks the tail constants, literal
small interval words, their sparse polynomials and all integer controls.
Full mode only; exact integers, generated inputs, no optional packages.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: object, label: str) -> None:
    """Keep every obligation active under optimized Python."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def interval_word(k: int, a: int, p: int, q: int) -> list[int]:
    """Raise exactly the intercepts in [K-q,K-p)."""
    prefixes = [(j * a) // k + int(k - q <= (a * j) % k < k - p) for j in range(k)] + [
        a
    ]
    return [prefixes[j + 1] - prefixes[j] for j in range(k)]


def rotations(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> tuple[int, list[int]]:
    """Direct affine composition and whole-conductor rotation recurrence."""
    numerator = exponent_sum = 0
    for exponent in word:
        numerator = multiplier * numerator + offset * (1 << exponent_sum)
        exponent_sum += exponent
    delta = (1 << exponent_sum) - multiplier ** len(word)
    require(delta != 0, 'nonzero control conductor')
    values = [numerator]
    for exponent in word[:-1]:
        value = multiplier * values[-1] + offset * delta
        require(value % (1 << exponent) == 0, 'exact numerator rotation')
        values.append(value >> exponent)
    require(
        multiplier * values[-1] + offset * delta == values[0] << word[-1],
        'literal rotation recurrence closes',
    )
    require(all(n % 2 for n in values), 'all rotated numerators odd')
    return delta, values


def quotient_root(k: int, a: int, delta: int) -> int:
    """Construct the L1053 quotient root from a Bezout relation."""
    u = pow(a, -1, k)
    v = (u * a - 1) // k
    require(u * a - v * k == 1, 'exact Bezout relation')
    r = pow(3, u, delta) * pow(pow(2, v, delta), -1, delta) % delta
    require(pow(r, k, delta) == 2 % delta, 'quotient root has Kth power 2')
    require(pow(r, a, delta) == 3 % delta, 'quotient root has Ath power 3')
    require(gcd((r - 1) * r, delta) == 1, 'normalizing multiplier is a unit')
    return r


def finite_remainder() -> None:
    """Enumerate the complete remainder after the analytic tail."""
    require(7**9 > 4 * 6**9, 'energy estimate starts at K=9')
    require(6**5000 > 1080**10 * 5**5000 * 500**133, 'tail starts at K=500')
    require(6**10 * 500**133 > 5**10 * 501**133, 'tail quotient increases')
    cells = cases = 0
    for k in range(2, 500):
        a = (3**k).bit_length()
        if gcd(k, a) != 1:
            continue
        cells += 1
        delta, m = (1 << a) - 3**k, a - k
        require(1 < delta < 3**k and 0 < m < k, 'coprime first-positive cell')
        r = quotient_root(k, a, delta)
        powers = [1]
        for _ in range(m):
            powers.append(powers[-1] * r % delta)
        survivors = []
        for p in range(1, m):
            left = 1 - powers[p]
            for q in range(p + 1, m + 1):
                cases += 1
                if (left + powers[q]) % delta == 0:
                    survivors.append((p, q))
        require(not survivors, f'complete cell K={k}, A={a} has no zero')
    require(cells == 305, 'complete first-positive cell count')
    require(cases == 4347724, 'complete interval pair count')
    print(f'Finite remainder: {cells} cells, {cases} pairs, no zero')


def literal_checks() -> None:
    """Independently reconstruct every small interval and its polynomial."""
    admissible = inadmissible = 0
    for k in range(2, 40):
        for a in range(k + 1, 2 * k):
            if gcd(a, k) != 1 or (1 << a) <= 3**k:
                continue
            m, delta = a - k, (1 << a) - 3**k
            root = quotient_root(k, a, delta)
            for p in range(1, k - 1):
                for q in range(p + 1, k):
                    word = interval_word(k, a, p, q)
                    require(sum(word) == a, 'literal interval preserves total')
                    require(
                        (min(word) >= 1) == (q <= m), 'exact admissibility boundary'
                    )
                    if q > m:
                        inadmissible += 1
                        continue
                    admissible += 1
                    shell = [0] * k
                    prefix = 0
                    for j, exponent in enumerate(word):
                        power, index = divmod(k * prefix - a * j + k - 1, k)
                        require(power >= 0, 'raised interval shell is integral')
                        shell[index] += 1 << power
                        prefix += exponent
                    polynomial = [2 * shell[-1] - shell[0]] + [
                        shell[j - 1] - shell[j] for j in range(1, k)
                    ]
                    target = [0] * k
                    target[0], target[p], target[q] = 1, -1, 1
                    require(
                        polynomial == target, 'direct literal three-term compression'
                    )
                    if k <= 12:
                        direct_delta, nums = rotations(word)
                        require(direct_delta == delta, 'literal full conductor')
                        actual = (1 - pow(root, p, delta) + pow(root, q, delta)) % delta
                        factor = (
                            (root - 1)
                            * pow(root, k - 1, delta)
                            * pow(pow(3, k - 1, delta), -1, delta)
                        ) % delta
                        require(
                            actual == nums[0] * factor % delta,
                            'literal numerator agrees with quotient evaluation',
                        )
    require(admissible == 47453, 'complete admissible small-word count')
    require(inadmissible > 0, 'inadmissible endpoint tests present')
    print(
        f'Literal checks: {admissible} admissible, {inadmissible} inadmissible intervals'
    )


def controls() -> None:
    """Keep actual integer control cycles, with their failed hypotheses."""
    cases = [
        (3, 1, -1, [1]),
        (3, 1, -5, [1, 2]),
        (3, 1, -17, [1, 1, 1, 2, 1, 1, 4]),
        (3, -1, 5, [1, 2]),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, 13, [1, 1, 5]),
        (5, 1, 17, [1, 3, 3]),
    ]
    for multiplier, offset, start, word in cases:
        delta, nums = rotations(word, multiplier, offset)
        require(nums[0] == start * delta, 'control start is the stated integer')
        require(all(n % delta == 0 for n in nums), 'control remains integral')
        require(delta < 0 if multiplier == 3 else delta > 0, 'control conductor sign')
    # Multiplication matrix of 1-alpha+alpha^2 in alpha^3=2.
    matrix = [[1, 2, -2], [-1, 1, 2], [1, -1, 1]]
    determinant = sum(
        matrix[0][j]
        * (
            matrix[1][(j + 1) % 3] * matrix[2][(j + 2) % 3]
            - matrix[1][(j + 2) % 3] * matrix[2][(j + 1) % 3]
        )
        for j in range(3)
    )
    require(determinant == 9 > (1 << 7) - 5**3 == 3, '5x+1 norm is too large')
    require(interval_word(3, 7, 1, 2) == [3, 1, 3], '5x+1 literal interval control')
    print('All sign and multiplier controls preserved')


def main() -> int:
    """Run the complete finite remainder and independent indexing checks."""
    evidence_parser(__doc__, quick=False).parse_args()
    finite_remainder()
    literal_checks()
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
