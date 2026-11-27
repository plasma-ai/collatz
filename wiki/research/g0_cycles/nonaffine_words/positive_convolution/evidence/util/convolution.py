"""Exact prefix matrices, carry crossings and finite feasibility checks.

No assertion carries an obligation: malformed exact inputs raise an error.
Finite inversions are used only for explicitly nonsingular test matrices.
"""

from fractions import Fraction as Q
from itertools import accumulate
from math import gcd, lcm


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def prefixes(word):
    values = (0, *accumulate(word))
    length, total = len(word), sum(word)
    return lambda j: values[j % length] + (j // length) * total


def numerator(word, multiplier=3):
    S = prefixes(word)
    return sum(multiplier ** (len(word) - 1 - j) * 2 ** S(j) for j in range(len(word)))


def conductor(word, multiplier=3):
    return 2 ** sum(word) - multiplier ** len(word)


def orbit(word, multiplier=3, forcing=1):
    D = conductor(word, multiplier)
    return tuple(
        Q(forcing * numerator(word[j:] + word[:j], multiplier), D)
        for j in range(len(word))
    )


def literal(word, multiplier=3, forcing=1):
    values = orbit(word, multiplier, forcing)
    for j, e in enumerate(word):
        x, y = values[j], values[(j + 1) % len(word)]
        require(
            e >= 1 and x.numerator % 2 and x.denominator % 2,
            'positive exponent and odd rational phase',
        )
        z = multiplier * x + forcing
        require(z == 2**e * y, 'literal edge')
        n = abs(z.numerator)
        require(n != 0 and (n & -n).bit_length() - 1 == e, 'exact edge valuation')
    return values


def primitive(word):
    for n in range(1, len(word) + 1):
        if len(word) % n == 0 and word[:n] * (len(word) // n) == word:
            return word[:n]
    raise ValueError('empty word')


def canonical(word):
    return min(word[j:] + word[:j] for j in range(len(word)))


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(1, total - length + 2):
        for tail in compositions(total - first, length - 1):
            yield (first,) + tail


def inverse(matrix):
    """Gauss-Jordan elimination over Q, refusing a singular input."""
    n = len(matrix)
    rows = [
        [Q(x) for x in row] + [Q(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for col in range(n):
        pivot = next((j for j in range(col, n) if rows[j][col]), None)
        if pivot is None:
            raise ValueError('singular matrix: use feasibility, not inversion')
        rows[col], rows[pivot] = rows[pivot], rows[col]
        scale = rows[col][col]
        rows[col] = [x / scale for x in rows[col]]
        for j in range(n):
            if j != col:
                scale = rows[j][col]
                rows[j] = [x - scale * y for x, y in zip(rows[j], rows[col])]
    require(
        all(rows[i][j] == int(i == j) for i in range(n) for j in range(n)),
        'inverse elimination',
    )
    return [row[n:] for row in rows]


def corrections(target, carries, multiplier=3):
    H = prefixes(target)
    K = len(target)
    R = max(carries) - min(carries)
    result = []
    if R > 3 * K:
        # Sum whole-lap crossings geometrically instead of materializing them.
        rho = Q(2 ** sum(target), multiplier**K)

        def geometric(lo, hi):
            if hi < lo:
                return Q(0)
            return rho**lo * (rho ** (hi - lo + 1) - 1) / (rho - 1)

        for j in range(K):
            k, value = j - carries[j], Q(0)
            for r in range(K):
                s = r - carries[r]
                positive = geometric((j - r) // K + 1, (k - s - 1) // K)
                negative = geometric((k - s) // K + 1, (j - r - 1) // K)
                value += (
                    (positive - negative)
                    * Q(multiplier) ** (k - s - 1)
                    * Q(2) ** (H(s) - H(k))
                )
            result.append(value)
        return result
    for j in range(K):
        k = j - carries[j]
        value = Q(0)
        for i in range(j - R + 1, j + R):
            s = i - carries[i % K]
            sign = int(i > j and s < k) - int(i < j and s > k)
            if sign:
                value += sign * Q(multiplier) ** (k - s - 1) * Q(2) ** (H(s) - H(k))
        result.append(value)
    return result


def guards(word, target, carries, beta, multiplier=3):
    K, S = len(word), prefixes(word)
    X, Y = orbit(word, multiplier), orbit(target, multiplier)
    require(len(set(X)) == K, 'spacing evidence uses a primitive source')
    ranks = {x: r for r, x in enumerate(sorted(X, reverse=True))}
    E = corrections(target, carries, multiplier)
    sorted_gaps, ordered_gaps = [], []
    for j in range(K):
        raw = [b * Q(2) ** S(j - t) for t, b in enumerate(beta)]
        z = sum(raw)
        weights = [x / z for x in raw]
        average = sum(a * X[(j - t) % K] for t, a in enumerate(weights))
        require(
            Y[(j - carries[j]) % K] == average + E[j], 'exact finite crossing identity'
        )
        delta = 2 * sum(r * a for r, a in enumerate(sorted(weights, reverse=True)))
        ordered = 2 * sum(a * ranks[X[(j - t) % K]] for t, a in enumerate(weights))
        require(ordered >= delta, 'rearrangement of the spacing deficits')
        sorted_gaps.append(E[j] - delta)
        ordered_gaps.append(E[j] - ordered)
    return max(sorted_gaps), max(ordered_gaps), E


class Cone:
    def __init__(self, word, multiplier=3):
        self.word, self.m = word, multiplier
        self.K, self.S = len(word), prefixes(word)
        self.D = abs(conductor(word, multiplier))
        self.matrix = [
            [Q(2) ** self.S(j - t) for t in range(self.K)] for j in range(self.K)
        ]
        inv = inverse(self.matrix)
        self.scale = lcm(*(x.denominator for row in inv for x in row))
        self.integer_inverse = [[int(x * self.scale) for x in row] for row in inv]

    def solve(self, target, carries):
        H = prefixes(target)
        rhs = [Q(self.m) ** c * Q(2) ** H(j - c) for j, c in enumerate(carries)]
        return tuple(
            sum(a * b for a, b in zip(row, rhs)) / self.scale
            for row in self.integer_inverse
        )

    def admit(self, target, carries, beta=None):
        K, S, H = self.K, self.S, prefixes(target)
        require(len(target) == K and sum(target) == sum(self.word), 'same counts')
        require(min(target) > 0, 'positive target exponents')
        require(
            len(carries) == K
            and len({(j - c) % K for j, c in enumerate(carries)}) == K,
            'carry labels are a permutation',
        )
        beta = tuple(map(Q, beta)) if beta is not None else self.solve(target, carries)
        require(len(beta) == K and min(beta) >= 0 and sum(beta) > 0, 'positive cone')
        require(
            all(gcd(x.denominator, self.D) == 1 for x in beta),
            'all coefficient denominators are full-conductor units',
        )
        for j, c in enumerate(carries):
            require(
                sum(b * Q(2) ** S(j - t) for t, b in enumerate(beta))
                == Q(self.m) ** c * Q(2) ** H(j - c),
                'forward convolution row',
            )
            r = H(j - c) - S(j)
            require(
                sum(b * Q(2) ** (S(j - t) - S(j)) for t, b in enumerate(beta))
                == Q(self.m) ** c * Q(2) ** r,
                'decorated inverse row',
            )
            require(H(j - c) - r == S(j), 'source prefix reconstruction')
        lam = (
            sum(
                b.numerator * pow(b.denominator, -1, self.D) * pow(self.m, -t, self.D)
                for t, b in enumerate(beta)
            )
            % self.D
        )
        require(
            (numerator(target, self.m) - lam * numerator(self.word, self.m)) % self.D
            == 0,
            'full prime-power conductor identity',
        )
        X, Y = literal(self.word, self.m), literal(target, self.m)
        require(X[0].denominator % Y[0].denominator == 0, 'reduced denominator divides')
        return beta, lam, X, Y


def candidate_rows(target, cap, emin, emax, multiplier=3):
    """All c in [0,cap]^K with distinct labels and necessary source ratios."""
    K, A, H = len(target), sum(target), prefixes(target)
    offset = (cap // K + 1) * A
    rhs = [
        [multiplier**c * 2 ** (H(j - c) + offset) for c in range(cap + 1)]
        for j in range(K)
    ]
    allowed = []
    for j in range(K):
        scale = 2**A if j == K - 1 else 1
        allowed.append(
            [
                [
                    d
                    for d in range(cap + 1)
                    if 2**emin * rhs[j][c]
                    <= scale * rhs[(j + 1) % K][d]
                    <= 2**emax * rhs[j][c]
                ]
                for c in range(cap + 1)
            ]
        )
    cs = [0] * K

    def visit(j, used, first):
        # An unused residue below j-cap-1 cannot be supplied at a later row.
        if cap < K and j > cap and not used & (1 << (j - cap - 1)):
            return
        if j == K:
            if first in allowed[-1][cs[-1]]:
                yield tuple(cs), [rhs[i][c] for i, c in enumerate(cs)], offset
            return
        for c in allowed[j - 1][cs[j - 1]]:
            bit = 1 << ((j - c) % K)
            if not used & bit:
                cs[j] = c
                yield from visit(j + 1, used | bit, first)

    for c in range(cap + 1):
        cs[0] = c
        yield from visit(1, 1 << ((-c) % K), c)


def bounded_cone(word, targets, cap, multiplier=3):
    cone = Cone(word, multiplier)
    counts = [0, 0, 0, 0]  # targets, ratio candidates, positive, admissible
    for target in targets:
        if canonical(target) == canonical(word):
            continue
        counts[0] += 1
        for carries, rhs, offset in candidate_rows(
            target, cap, min(word), max(word), multiplier
        ):
            counts[1] += 1
            nums = []
            for row in cone.integer_inverse:
                n = sum(a * b for a, b in zip(row, rhs))
                if n < 0:
                    break
                nums.append(n)
            if len(nums) != len(word):
                continue
            counts[2] += 1
            beta = tuple(Q(n, cone.scale * 2**offset) for n in nums)
            if all(gcd(b.denominator, cone.D) == 1 for b in beta):
                counts[3] += 1
                # Full independent row/valuation replay for any admitted target.
                cone.admit(target, carries, beta)
    return tuple(counts)
