"""Exact finite checks for positive block cones and their extraction boundary.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/evidence/main.py

Default full coverage: coprime binary floor words of length at most 16,
every ordered determinant-one pair, every mixed label word of length 2--6,
and two runs with counts 1--4. Also tests arbitrary binary prototypes of
length at most 5 on three fixed switching patterns, the exact three-type
and nonliteral-refinement controls, and mixed Cramer returns with at most
four runs of length 0--3. Exact integer/Fraction arithmetic; a few seconds;
no outputs or network access. These finite checks corroborate the proofs,
not a uniform extraction theorem. --quick limits floor words to length 8
and arbitrary prototypes to length 3; all named controls remain.
"""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def data(word: str) -> tuple[int, int, int, int]:
    """Compute the affine matrix by chronological composition."""
    require(bool(word) and set(word) <= {'0', '1'}, 'nonempty binary word required')
    a, b, s = 1, 1, 0
    for symbol in word:
        if symbol == '1':
            a, s = 3 * a, 3 * s + b
        b *= 2
    return len(word), word.count('1'), b - a, s


def direct_numerator(word: str) -> int:
    return sum(2**i * 3**word[i + 1:].count('1')
               for i, bit in enumerate(word) if bit == '1')


def sf6(value: int) -> int:
    value = abs(value)
    require(value != 0, 'smooth removal of zero is undefined')
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value


def aggregate(blocks: tuple[str, ...], labels: tuple[int, ...]) -> list[int]:
    rows = [data(blocks[j]) for j in labels]
    suffix = sum(row[1] for row in rows)
    prefix = 0
    weights = [0] * len(blocks)
    for j, (length, ones, _, _) in zip(labels, rows, strict=True):
        suffix -= ones
        weights[j] += 2**prefix * 3**suffix
        prefix += length
    return weights


def verify_word(blocks: tuple[str, ...], labels: tuple[int, ...]) -> tuple[int, int, list[int]]:
    word = ''.join(blocks[j] for j in labels)
    rows = [data(block) for block in blocks]
    _, _, d, s = data(word)
    weights = aggregate(blocks, labels)
    require(d == sum(c * row[2] for c, row in zip(weights, rows, strict=True)),
            'conductor composition failed')
    require(s == sum(c * row[3] for c, row in zip(weights, rows, strict=True)),
            'numerator composition failed')
    require(s == direct_numerator(word), 'independent numerator sum failed')
    return d, s, weights


def lower_word(length: int, ones: int) -> str:
    return ''.join(str((i + 1) * ones // length - i * ones // length)
                   for i in range(length))


def run_floor_pairs(checker: Checker, limit: int) -> None:
    rows = [(n, k, lower_word(n, k)) for n in range(1, limit + 1)
            for k in range(n + 1) if gcd(n, k) == 1]
    pairs = mixed = two_runs = 0
    patterns = [labels for count in range(2, 7)
                for labels in product(range(2), repeat=count) if len(set(labels)) == 2]
    for nu, ku, u in rows:
        for nv, kv, v in rows:
            if nu * kv - ku * nv != 1:
                continue
            pairs += 1
            _, _, du, su = data(u)
            _, _, dv, sv = data(v)
            x = du * sv - su * dv
            require(u + v == lower_word(nu + nv, ku + kv), 'mediant floor word failed')
            require(x == 3**ku * 2**(nv - 1), 'floor-word commutator failed')
            require([i for i, (a, b) in enumerate(zip(u + v, v + u, strict=True))
                     if a != b] == [nv - 1, nv], 'unique adjacent exchange failed')
            if du * dv <= 0:
                continue
            for labels in patterns:
                d, s, weights = verify_word((u, v), labels)
                common = gcd(abs(d), s)
                require(gcd(*weights) % common == 0 and 2 * common <= abs(d),
                        'same-sign arbitrary switching consumer failed')
                mixed += 1
            for m, n in product(range(1, 5), repeat=2):
                d, s, _ = verify_word((u, v), (0,) * m + (1,) * n)
                common = gcd(abs(d), s)
                qu, qv = data(u * m)[2] // du, data(v * n)[2] // dv
                require(gcd(qu, qv) % common == 0 and 3 * common <= abs(d),
                        'two-run divisor or bound failed')
                two_runs += 1
    checker.check('complete adjacent-floor identities and both same-sign consumers',
                  pairs > 0 and mixed > 0 and two_runs > 0,
                  f'pairs={pairs}, mixed={mixed}, two_runs={two_runs}')
    print(f'floor coverage: pairs={pairs}, mixed={mixed}, two_runs={two_runs}')


def run_general_pairs(checker: Checker, limit: int) -> None:
    words = [''.join(bits) for n in range(1, limit + 1)
             for bits in product('01', repeat=n)]
    count = applicable = 0
    patterns = ((0, 1), (0, 0, 1, 0, 1, 1), (0, 1, 0, 0, 1))
    for u, v in product(words, repeat=2):
        _, _, du, su = data(u)
        _, _, dv, sv = data(v)
        x = du * sv - su * dv
        if x == 0:
            continue
        for labels in patterns:
            d, s, (cu, cv) = verify_word((u, v), labels)
            common = gcd(abs(d), s)
            h = gcd(cu, cv)
            require(du * s - su * d == x * cv and dv * s - sv * d == -x * cu,
                    'Cramer minors failed')
            require(sf6(x) * h % common == 0, 'whole-gcd divisor failed')
            if du * dv > 0:
                require(common * (abs(du) + abs(dv)) <= abs(d) * sf6(x),
                        'ratio bound failed')
                if sf6(x) < abs(du) + abs(dv):
                    require(common < abs(d), 'strict consumer failed')
                    applicable += 1
            count += 1
    checker.check('general prototypes retain both conductor signs and nonsmooth mismatches',
                  count > 0 and applicable > 0)
    print(f'general coverage: words={count}, strict_consumers={applicable}')


def run_refinement_controls(checker: Checker) -> None:
    blocks = ('0', '01', '001')
    labels = (0, 0, 2, 1)
    d, s, weights = verify_word(blocks, labels)
    rows = [data(block) for block in blocks]
    minors = [rows[i][2] * rows[j][3] - rows[i][3] * rows[j][2]
              for i in range(3) for j in range(i + 1, 3)]
    common = gcd(abs(d), s)
    checker.check('three smooth minors do not divide each actual coefficient',
                  (d, s, common, weights, minors) ==
                  (119, 112, 7, [27, 32, 12], [2, 4, -6])
                  and all(sf6(x) == 1 for x in minors)
                  and reduce(gcd, weights) % common != 0)
    refined = (weights[0] + 3 * weights[2], weights[1] + 2 * weights[2])
    checker.check('positive integral refinement restores exact coefficient divisibility',
                  refined == (63, 56) and gcd(*refined) == common
                  and d == sum(refined) and s == 2 * refined[1])
    nd, ns = data('00011')[2:]
    checker.check('a column refinement need not be a literal parsing',
                  (nd, ns) == (23, 40) and (nd - ns // 2, ns // 2) == (3, 20)
                  and '00011'.endswith('11'))
    td, ts = data('10')[2:]
    checker.check('rational cone refinement cannot drop its denominator cost',
                  (td, ts) == (1, 1) and gcd(td, ts) == td
                  and Fraction(1, 2) * (1 + 1) == td
                  and Fraction(1, 2) * (0 + 2) == ts
                  and 2 * gcd(td, ts) > td)
    # The pivot 0 gives X_j=S_j. Retain the whole residual, not each weight.
    h = 2
    residual = sum(c * row[3] // h for c, row in zip(weights, rows, strict=True))
    checker.check('weighted pivot residual includes the original whole gcd',
                  residual == 56 and residual % common == 0 and 0 < residual < d)
    wrong = weights[2]
    checker.check('dropping the weighted sum fails on the same actual word',
                  wrong % common != 0)


def run_mixed_returns(checker: Checker) -> None:
    u, v = '01', '1'
    nu, ku, du, su = data(u)
    nv, kv, dv, sv = data(v)
    x = du * sv - su * dv
    count = 0
    for size in range(1, 5):
        for runs in product(range(4), repeat=size):
            if sum(runs) == 0:
                continue
            zs = []
            for j in range(size):
                rotated = runs[j:] + runs[:j]
                labels = tuple(label for run in rotated for label in (0,) * run + (1,))
                d, s, weights = verify_word((u, v), labels)
                value = Fraction(s, d)
                y = (du * value - su) / x
                require(y == Fraction(weights[1], d), 'mixed Cramer coefficient failed')
                q = value.denominator
                require(y.denominator == q // gcd(q, du), 'denominator recovery failed')
                require((x * y + su) / du == value, 'inverse congruence recovery failed')
                zs.append(y / 2**(nu * runs[j]))
            for j in range(size):
                nxt = (j + 1) % size
                require(2**(nv + nu * runs[nxt]) * zs[nxt]
                        == 3**(kv + ku * runs[j]) * zs[j] + 1,
                        'induced lagged-run equation failed')
                count += 1
    checker.check('mixed-sign coordinates and full induced conductor costs', count > 0)
    print(f'mixed-return rows={count}')
    conjugated = []
    for block in (u, v):
        length, ones, _, offset = data(block)
        slope = Fraction(3**ones, 2**length)
        new_offset = (3**ones * su + du * offset - 2**length * su) / Fraction(2**length * x)
        conjugated.append((slope, new_offset))
    second_pivot = conjugated[0][1] * 2**nu
    second_other = conjugated[1][1] * 2**nv
    second_minor = du * second_other - second_pivot * dv
    checker.check('conjugated numerators force identity at the second normalization',
                  conjugated == [(Fraction(3, 4), Fraction(0)),
                                 (Fraction(3, 2), Fraction(1, 2))]
                  and second_pivot == 0 and second_minor == du)
    pd, ps, pw = verify_word(('001', '1'), (0, 1, 1))
    pq = abs(pd) // gcd(pd, ps)
    old = [Fraction(76, 5), Fraction(31, 5), Fraction(49, 5)]
    ys = [(5 * value - 4) / 9 for value in old]
    checker.check('nonunit pivot cancels exactly the original reduced denominator',
                  (pd, ps, pq) == (5, 76, 5) and Fraction(pw[1], pd) == 8
                  and ys == [8, 3, 5] and all(y.denominator == pq // gcd(pq, 5) for y in ys))
    checker.check('positive transformed cycle fails the retained inverse congruence',
                  Fraction(3 * ys[0], 8) == ys[1]
                  and Fraction(3 * ys[1] + 1, 2) == ys[2]
                  and Fraction(3 * ys[2] + 1, 2) == ys[0]
                  and all((9 * y + 4) % 5 != 0 for y in ys))
    checker.check('negative attained control preserves the coordinate and unit equations',
                  data('011') == (3, 2, -1, 10)
                  and Fraction(3 * (-10) + 2, 4) == -7
                  and Fraction(3 * (-7) + 1, 2) == -10
                  and Fraction(3 * (-4), 4) == -3
                  and Fraction(3 * (-3) + 1, 2) == -4)
    checker.check('integer branch domain retains its missing residue class',
                  all((3 * y) % 4 != 0 and (3 * y + 1) % 2 != 0
                      for y in range(2, 100, 4)))


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    run_floor_pairs(checker, 8 if args.quick else 16)
    run_general_pairs(checker, 3 if args.quick else 5)
    run_refinement_controls(checker)
    run_mixed_returns(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
