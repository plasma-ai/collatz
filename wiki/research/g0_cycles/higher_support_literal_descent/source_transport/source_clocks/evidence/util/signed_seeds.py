"""Source-only signed four-phase seeds, followed by exact actual returns.

This is a first test of a literal repair, not a coverage theorem. The selector
does not receive a target word. All coefficients are nonzero, sum to one, and
have absolute value at most three; small controls use their available phases.
"""
import itertools
import json
from fractions import Fraction
from math import gcd

from quotient_recovery import cycle, require


def oddpart(n):
    return n // (n & -n)


def canon_cycle(ns):
    return min(ns[i:] + ns[:i] for i in range(len(ns)))


def trace(n, q, m, b, steps, max_num):
    seen, ns, es = {}, [], []
    for _ in range(steps + 1):
        if n in seen:
            j = seen[n]
            return ns[:j], ns[j:], es[j:]
        if n <= 0 or n > max_num:
            return None
        seen[n] = len(ns)
        ns.append(n)
        nxt = m * n + b * q
        if nxt <= 0:
            return None
        e = (nxt & -nxt).bit_length() - 1
        if e == 0:
            raise ArithmeticError('odd row did not have positive valuation')
        es.append(e)
        n = nxt >> e
    return None


def run(name, w, m=3, b=1, cancel=None):
    xs = cycle(w, m, b)
    # Sign-normalized controls are tested by conjugation below.
    require(min(xs) > 0, 'positive source expected')
    q = xs[0].denominator
    require(all(x.denominator == q for x in xs), 'shared conductor')
    ns = [int(x * q) for x in xs]
    M = max(ns)
    K = len(w)
    require(len(set(xs)) == K, 'rank measured on primitive original source')
    support = min(4, K)
    coefficients = [c for c in itertools.product((-3, -2, -1, 1, 2, 3), repeat=support)
                    if sum(c) == 1]
    seeds = {}
    checked = positive = 0
    for ids in itertools.combinations(range(K), support):
        for c in coefficients:
            checked += 1
            n = sum(ci * ns[i] for ci, i in zip(c, ids))
            if n <= 0:
                continue
            n = oddpart(n)
            if n >= M:
                continue
            positive += 1
            g = gcd(n, q)
            nq, qq = n // g, q // g
            if cancel is not None and qq % cancel == 0:
                continue
            seeds.setdefault((nq, qq), (ids, c))
    returns, trivial, no_return = {}, 0, 0
    for (n, qq), (ids, cs) in seeds.items():
        # Same original maximum bound, independent of presentation/repetition.
        ret = trace(n, qq, m, b, 2 * K, M * qq // q)
        if ret is None:
            no_return += 1
            continue
        prefix, cyc, exps = ret
        require(cycle(tuple(exps), m, b) == [Fraction(t, qq) for t in cyc],
                'first-repeat literal closure')
        if len(cyc) == 1:
            trivial += 1
            continue
        if len(cyc) < K or (len(cyc) == K and Fraction(max(cyc), qq) < max(xs)):
            key = (qq, tuple(canon_cycle(cyc)))
            returns.setdefault(key, {'seed': str(Fraction(n, qq)),
                                    'source_indices': ids, 'coefficients': cs,
                                    'transient': [str(Fraction(t, qq)) for t in prefix],
                                    'target_states': [str(Fraction(t, qq)) for t in cyc],
                                    'target_word': exps, 'period': len(cyc),
                                    'target_max': str(Fraction(max(cyc), qq)),
                                    'target_conductor': qq})
    return {'name': name, 'word': w, 'm': m, 'b': b, 'source_conductor': q,
            'source_max': str(max(xs)), 'coefficient_laws': len(coefficients),
            'coefficient_tuples_tested': checked, 'positive_bounded': positive,
            'filtered_seeds': len(seeds), 'trivial': trivial,
            'not_returned_in_bound': no_return,
            'accepted': list(returns.values())}


def main():
    cases = [
        ('retained', (1,) * 12 + (2, 3, 7), 3, 1, 186793),
        ('quotient_fail_269', tuple(map(int, '1111125114')), 3, 1, None),
        ('quotient_fail_1319', tuple(map(int, '111121132135')), 3, 1, None),
        ('quotient_fail_1909', tuple(map(int, '11112143113122')), 3, 1, None),
        ('minus5', (1, 2), 3, -1, None),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1, None),
        ('five13', (1, 1, 5), 5, 1, None),
        ('five17', (1, 3, 3), 5, 1, None),
        ('five1', (1, 4), 5, 1, None),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59, None),
        ('offset281', (5, 1, 2, 3), 3, 281, None),
    ]
    for args in cases:
        result = run(*args)
        if args[0].startswith('minus'):
            w = args[1]
            require(cycle(w, 3, 1) == [-t for t in cycle(w, 3, -1)],
                    'negative ordinary conjugate')
            result['negative_control_checked'] = True
        print(json.dumps(result), flush=True)


if __name__ == '__main__':
    main()
