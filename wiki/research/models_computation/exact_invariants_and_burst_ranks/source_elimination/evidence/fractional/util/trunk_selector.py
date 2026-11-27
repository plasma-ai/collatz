"""Complete one-Q-branch decision along the compressed integral trunk.

The large tail is excluded arithmetically, not sampled. No unbounded inverse
depth or fixed-original coverage conclusion is asserted.
"""
from .common import OUTPUT, record_check

import json
from pathlib import Path
import time

from .parents import Parents, pi, q, rho, roots, v3

CHECKS = 0


def check(ok, context):
    global CHECKS
    CHECKS += 1
    record_check(ok, locals().get('why', locals().get('reason', locals().get('context', 'exact predicate'))))
    if not ok:
        raise AssertionError(context)


def selected_parents(engine, x):
    """All eligible parents; split finitely many low paddings from one log."""
    found = []
    for i, r in roots(x):
        A = engine.max_padding(r)
        if A < 1 or r % 3 == 0:
            continue
        first_large = 1
        while (r * 2**first_large + 1) * 2**(engine.K-1) < engine.R * 3**(engine.K-1):
            first_large += 1
        candidates = list(range(1, min(first_large, A+1)))
        residue = -pow(r % engine.mod, -1, engine.mod) % engine.mod
        large = engine.logs.get(residue)
        if large is not None and first_large <= large <= A:
            candidates.append(large)
        for a in candidates:
            result = engine.candidate(r, a)
            if result:
                parent, leg = result
                check(q(parent) == x and rho(parent) < engine.R,
                      'selected literal Q parent and original rank')
                found.append((parent, {'fiber_index': i, 'padding': a, 'odds': leg['odds']}))
    return found


def tail_cutoff(max_a):
    j = 1
    while 3**(j-1) <= max_a:
        j += 1
    return j


def small_tests():
    for R in (16, 33, 64, 129, 256):
        engine = Parents(R)
        for j in range(1, 5):
            for v in (1, 5, 7, 11, 13):
                target = (j, v)
                actual = {p for p, _ in selected_parents(engine, target)}
                expected = {p for p, _ in engine.all(target)}
                check(actual == expected, ('split selector complete', R, target))
    for d in range(1, 13):
        for u in (1, 5, 7, 11):
            n = 3**d*u
            engine = Parents(n+1)
            cut = tail_cutoff(engine.max_a)
            for j in range(1, d+1):
                X = 3**j*4**(d+1-j)*u+1
                check(pi(X)[0] == 1 and X >= 4*n+1, 'one-root trunk state')
                if j >= cut:
                    check(not list(engine.all(pi(X))), 'whole arithmetic tail has no parent')
            for a in range(1, engine.max_a+1, 2):
                S, _ = v3(2**a+1)
                check(S == 1+v3(a)[0], 'elementary odd-exponent valuation')
                check(2**(a+S)*3 >= 4*3**S, 'noncontracting low valuation factor')


def hard(ell, d):
    began = time.monotonic()
    n = 3**d
    engine = Parents(n+1)
    cut = tail_cutoff(engine.max_a)
    check(cut <= d and 3**(cut-1) > engine.max_a, 'tail condition')
    X = 4**(d+1)+1
    rows = []
    for j in range(cut):
        check(X == 3**j*4**(d+1-j)+1, 'trunk integer retained')
        got = selected_parents(engine, pi(X))
        rows.append({'trunk_index': j,
                     'reducing_parent_legs': [leg for _, leg in got]})
        X = 3*(X-1)//4+1
    original = selected_parents(engine, pi(n))
    return {'ell': ell, 'd': d, 'u': 1, 'original_rank_bits': (n+1).bit_length(),
            'max_padding_bound': engine.max_a, 'log_modulus_exponent': engine.K,
            'explicit_trunk_indices': rows,
            'arithmetically_excluded_tail': [cut, d],
            'tail_reason': 'a<3^(j-1) forces v3(2^a X_j+1)=1+v3(a)<j for odd a; rank factor >=4/3',
            'original_reducing_parent_legs': [leg for _, leg in original],
            'elapsed_seconds': round(time.monotonic()-began, 3)}


def main():
    small_tests()
    rows = [hard(3, 5643), hard(4, 50443)]
    result = {'scope': 'All one-Q branches at every X_j, 0<=j<=d, of the fixed compressed trunk only.',
              'checks': CHECKS, 'hard': rows}
    (OUTPUT/'trunk_selector.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
