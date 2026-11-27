"""Exact evidence for L2173. Full run: seconds to a minute, integer/Fraction arithmetic and modular rank lower bounds. Reads the declared L2171 literal fixture; no cached output or cycle exclusion."""

import json
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

FIX = (
    Path(__file__).resolve().parents[2]
    / 'L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json'
)


def rational_cycle(word, mult=3, offset=1):
    n, p = (0, 1)
    for e in word:
        n = mult * n + offset * p
        p <<= e
    q = p - mult ** len(word)
    out, v = ([], n)
    for e in word:
        out.append(v)
        v, rem = divmod(mult * v + offset * q, 1 << e)
        if not rem == 0:
            raise ValueError('Exact invariant failed: rem == 0')
    if not v == n:
        raise ValueError('Exact invariant failed: v == n')
    g = gcd(q, *out)
    out, q = ([x // g for x in out], q // g)
    if q < 0:
        out, q = ([-x for x in out], -q)
    return (out, q)


def F(v, word):
    out = [0] * len(word)
    for i, e in enumerate(word):
        out[(i + 1) % len(word)] = (1 << e) * v[i]
    return out


def seeds(word, mult=3, only_one=False):
    out, first = ([], {})
    for i, e in enumerate(word):
        if only_one and e != 1:
            continue
        if e not in first:
            first[e] = i
            continue
        h = [0] * len(word)
        h[i], h[first[e]] = (1, -1)
        a = [x - mult * y for x, y in zip(F(h, word), h)]
        if not sum(a) == 0:
            raise ValueError('Exact invariant failed: sum(a) == 0')
        out.append((a, h))
    return out


def rank_profile(word, mult=3, only_one=False, prime=None):
    current = [a for a, _ in seeds(word, mult, only_one)]
    basis, profile = ({}, [])
    for depth in range(len(word) + 1):
        for a in current:
            v = [Fraction(x) for x in a] if prime is None else [x % prime for x in a]
            for j in sorted(basis):
                z = v[j]
                if z:
                    v = [x - z * y for x, y in zip(v, basis[j])]
                    if prime:
                        v = [x % prime for x in v]
            if any(v):
                j = next((i for i, x in enumerate(v) if x))
                z = v[j]
                basis[j] = (
                    [x / z for x in v]
                    if prime is None
                    else [x * pow(z, -1, prime) % prime for x in v]
                )
        profile.append(len(basis))
        if len(basis) == len(word) or (depth and profile[-1] == profile[-2]):
            return profile
        current = [F(a, word) for a in current]
    raise AssertionError('No stabilization')


def one_prediction(word):
    inds = [i for i, e in enumerate(word) if e == 1]
    if not inds:
        return (0, [])
    K, E = (len(word), sum(word))
    gaps = []
    for k, i in enumerate(inds):
        L = (inds[(k + 1) % len(inds)] - i) % K or K
        S = sum((word[(i + j) % K] for j in range(L)))
        gaps.append((L, S))
    if any((S * K != E * L for L, S in gaps)):
        return (K, gaps)
    g = gcd(*(L for L, S in gaps))
    if not E * g % K == 0:
        raise ValueError('Exact invariant failed: E * g % K == 0')
    return (K - g, gaps)


def integer_diagonalize(rows, P, Q):
    """Exact integer row operations including back elimination and all gcds."""
    basis = {}

    def primitive(a, b):
        if not sum((x * y for x, y in zip(a, P))) == Q * b:
            raise ValueError(
                'Exact invariant failed: sum((x * y for x, y in zip(a, P))) == Q * b'
            )
        g = gcd(*a)
        if not g:
            if not not b:
                raise ValueError('Exact invariant failed: not b')
            return (a, b, None)
        if b % g:
            return (
                a,
                b,
                {
                    'coefficients': a,
                    'rhs': b,
                    'gcd': g,
                    'primitive_rhs': str(Fraction(b, g)),
                    'support': sum((x != 0 for x in a)),
                },
            )
        return ([x // g for x in a], b // g, None)

    def eliminate(a, b, u, v, j):
        g = gcd(a[j], u[j])
        s, t = (u[j] // g, a[j] // g)
        return primitive([s * x - t * y for x, y in zip(a, u)], s * b - t * v)

    for a, b in rows:
        a, b, bad = primitive(list(a), b)
        if bad:
            return (len(basis), bad)
        for j in sorted(basis):
            if a[j]:
                a, b, bad = eliminate(a, b, *basis[j], j)
                if bad:
                    return (len(basis), bad)
        if not any(a):
            continue
        j = next((i for i, x in enumerate(a) if x))
        for k in sorted(basis):
            u, v = basis[k]
            if u[j]:
                u, v, bad = eliminate(u, v, a, b, j)
                if bad:
                    return (len(basis), bad)
                basis[k] = (u, v)
        basis[j] = (a, b)
    return (len(basis), None)


def division_profile(P, Q, word, mult=3, offset=1):
    current = seeds(word, mult)
    all_rows, out = ([], [])
    for depth in range(len(set(word)) + 2):
        for a, h in current:
            b = offset * sum(h)
            if not a == [x - mult * y for x, y in zip(F(h, word), h)]:
                raise ValueError(
                    'Exact invariant failed: a == [x - mult * y for x, y in zip(F(h, word), h)]'
                )
            if not sum((x * y for x, y in zip(a, P))) == Q * b:
                raise ValueError(
                    'Exact invariant failed: sum((x * y for x, y in zip(a, P))) == Q * b'
                )
            all_rows.append((a, b))
        rank, bad = integer_diagonalize(all_rows, P, Q)
        out.append({'depth': depth, 'rank_before_failure': rank, 'bad': bad})
        if bad or rank == len(word):
            if Q == 1:
                if not bad is None:
                    raise ValueError('Exact invariant failed: bad is None')
            return out
        current = [(F(a, word), F(h, word)) for a, h in current]
    return out


def compositions(total, length):
    for cuts in combinations(range(1, total), length - 1):
        yield [b - a for a, b in zip((0,) + cuts, cuts + (total,))]


def run():
    fixture = json.loads(FIX.read_text())
    w5 = fixture['zero_sum_control']['word']
    w17 = [2, 1, 1, 2, 1, 2, 3, 1, 1, 1, 2, 2, 2, 1, 1, 4, 1, 3]
    cases = {
        'normalized5': (w5, 3, 1),
        'integer5': (w5, 3, 5),
        'normalized17': (w17, 3, 1),
        'integer17': (w17, 3, 17),
        'minus5': ([1, 2], 3, -1),
        'minus17': ([1, 1, 1, 2, 1, 1, 4], 3, -1),
        'five13': ([1, 1, 5], 5, 1),
        'five17': ([1, 3, 3], 5, 1),
        'integer59': ([1, 2, 1, 2, 1, 3], 3, 59),
        'trivial': ([2], 3, 1),
        'exception122': ([1, 2, 2], 3, 1),
        'repeated122': ([1, 2, 2, 1, 2, 2], 3, 1),
    }
    out = {'cases': {}}
    for name, (word, mult, offset) in cases.items():
        P, Q = rational_cycle(word, mult, offset)
        one = rank_profile(word, mult, only_one=True)
        predicted, gaps = one_prediction(word)
        if not one[-1] == predicted:
            raise ValueError('Exact invariant failed: one[-1] == predicted')
        all_profile = rank_profile(word, mult)
        if 3 * len(word) < 2 * sum(word) < 4 * len(word):
            if not all_profile[-1] == len(word):
                raise ValueError('Exact invariant failed: all_profile[-1] == len(word)')
            if not len(all_profile) - 1 <= len(set(word)):
                raise ValueError(
                    'Exact invariant failed: len(all_profile) - 1 <= len(set(word))'
                )
        div = division_profile(P, Q, word, mult, offset)
        out['cases'][name] = {
            'word': word,
            'P': P,
            'Q': Q,
            'all_class_ranks': all_profile,
            'one_class_ranks': one,
            'one_gaps': gaps,
            'division': div,
        }
        print(
            name,
            'all',
            all_profile,
            'one',
            one,
            'division',
            [
                (
                    r['depth'],
                    r['rank_before_failure'],
                    None if r['bad'] is None else r['bad']['primitive_rhs'],
                )
                for r in div
            ],
            flush=True,
        )
    count = 0
    for K in range(2, 9):
        for E in range(3 * K // 2 + 1, 2 * K):
            for word in compositions(E, K):
                profile = rank_profile(word, prime=1000003)
                if not profile[-1] == K:
                    raise ValueError('Exact invariant failed: profile[-1] == K')
                if not len(profile) - 1 <= len(set(word)):
                    raise ValueError(
                        'Exact invariant failed: len(profile) - 1 <= len(set(word))'
                    )
                predicted, gaps = one_prediction(word)
                one = rank_profile(word, only_one=True, prime=1000003)
                if not one[-1] == predicted:
                    raise ValueError('Exact invariant failed: one[-1] == predicted')
                if 4 * E < 7 * K and predicted < K:
                    if not K % 3 == 0:
                        raise ValueError('Exact invariant failed: K % 3 == 0')
                    if not any(
                        (
                            word
                            == ([1, 2, 2] * (K // 3))[r:] + ([1, 2, 2] * (K // 3))[:r]
                            for r in range(3)
                        )
                    ):
                        raise ValueError(
                            'Exact invariant failed: any((word == ([1, 2, 2] * (K // 3))[r:] + ([1, 2, 2] * (K // 3))[:r] for r in range(3)))'
                        )
                count += 1
    out['exhaustive_compositions'] = count
    print('composition checks', count, flush=True)
    word = fixture['word']
    profile = rank_profile(word, prime=1000003)
    one = rank_profile(word, only_one=True, prime=1000003)
    if not profile[-1] == one[-1] == len(word):
        raise ValueError('Exact invariant failed: profile[-1] == one[-1] == len(word)')
    out['fixture_modular_rank_lower_bounds'] = {
        'prime': 1000003,
        'all': profile,
        'one': one,
        'J': len(set(word)),
        'n1': word.count(1),
    }
    print('fixture modular ranks', out['fixture_modular_rank_lower_bounds'], flush=True)
    out['sharp_family'] = []
    for J in range(3, 13):
        B = sum(range(2, J + 1))
        N = 0
        while 2 ** (N + 1 + B) > 3 ** (N + J):
            N += 1
        word = [1] * N + list(range(2, J + 1))
        K, E = (len(word), sum(word))
        if not (3**K < 2**E and 2 ** (E + 1) < 3 ** (K + 1)):
            raise ValueError(
                'Exact invariant failed: 3 ** K < 2 ** E and 2 ** (E + 1) < 3 ** (K + 1)'
            )
        P, Q = rational_cycle(word)
        if not (min(P) > Q and len(set(P)) == K):
            raise ValueError('Exact invariant failed: min(P) > Q and len(set(P)) == K')
        if not all(
            (3 * P[i] + Q == (1 << e) * P[(i + 1) % K] for i, e in enumerate(word))
        ):
            raise ValueError(
                'Exact invariant failed: all((3 * P[i] + Q == (1 << e) * P[(i + 1) % K] for i, e in enumerate(word)))'
            )
        ranks = rank_profile(word, prime=1000003)
        expected = list(range(N - 1, K + 1))
        if not (ranks == expected and len(ranks) - 1 == J):
            raise ValueError(
                'Exact invariant failed: ranks == expected and len(ranks) - 1 == J'
            )
        record = {
            'J': J,
            'N': N,
            'K': K,
            'E': E,
            'P': P,
            'Q': Q,
            'modular_rank_lower_bounds': ranks,
        }
        out['sharp_family'].append(record)
        print('sharp family', J, N, K, E, 'depth', len(ranks) - 1, flush=True)
    if not (9 > 8 and 10000 < 128 * 81 and (10648 < 32 * 343)):
        raise ValueError(
            'Exact invariant failed: 9 > 8 and 10000 < 128 * 81 and (10648 < 32 * 343)'
        )
    return out


def main():
    from tools import Checker, evidence_parser

    evidence_parser(
        'Exact propagation ranks and integer controls.', quick=False
    ).parse_args()
    checker = Checker()
    out = run()
    checker.check(
        'all positive compositions in the declared range',
        out['exhaustive_compositions'] == 8045,
    )
    checker.check('ten sharp-family instances checked', len(out['sharp_family']) == 10)
    for name in [
        'integer5',
        'integer17',
        'minus5',
        'minus17',
        'five13',
        'five17',
        'integer59',
        'trivial',
    ]:
        checker.check(
            name + ': all primitive divisions compatible',
            all((r['bad'] is None for r in out['cases'][name]['division'])),
        )
    for name in ['normalized5', 'normalized17', 'exception122']:
        checker.check(
            name + ': noninteger row recovered',
            out['cases'][name]['division'][-1]['bad'] is not None,
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
