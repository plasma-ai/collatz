"""Test a concrete short target family against the binary conductor panel."""

from storage import output_path
import json
from pathlib import Path
from binary_conductor import source_words, carry
from math import gcd
from transfer_checks import compose, affine, cycle
from fractions import Fraction as F


def main():
    root = output_path('')
    data = json.loads((root / 'binary_conductor.json').read_text())
    failures = []
    count = 0
    for panel in data['panels']:
        n, A, D = (panel['n'], panel['A'], panel['D'])
        candidates = [(1,) * (n - 1) + (A - n + 1,)]
        for i in range(n - 1):
            for a in range(2, A - n + 1):
                b = A - n + 2 - a
                candidates.append((1,) * i + (a,) + (1,) * (n - i - 2) + (b,))
        candidates = sorted(((carry(w), w) for w in candidates))
        for C, u in source_words(n, A):
            count += 1
            G = gcd(C, D)
            good = next(
                ((cv, v) for cv, v in candidates if cv < C and cv % G == 0), None
            )
            if good is None:
                failures.append(dict(n=n, A=A, D=D, source=u, C=C, G=G, d=D // G))
    u = (1, 2, 1, 2, 1, 2, 2, 2)
    v = (1, 1, 1, 1, 1, 1, 2, 5)
    h = (F(146), F(-1191))
    if not (carry(u) == 13349 and carry(v) == 6433):
        raise RuntimeError('Failed obligation: carry(u) == 13349 and carry(v) == 6433')
    if not compose(affine(v), h) == compose(h, affine(u)):
        raise RuntimeError(
            'Failed obligation: compose(affine(v), h) == compose(h, affine(u))'
        )
    if not cycle(u)[0] == min(cycle(u)) == F(1907, 233):
        raise RuntimeError(
            'Failed obligation: cycle(u)[0] == min(cycle(u)) == F(1907, 233)'
        )
    if not min(cycle(v)) == F(919, 233):
        raise RuntimeError('Failed obligation: min(cycle(v)) == F(919, 233)')
    u2 = (1, 2, 1, 2, 2, 1, 2, 2, 2)
    v2 = (1, 1, 1, 1, 1, 1, 3, 2, 4)
    h2 = (F(2603), F(-10282))
    if not (carry(u2) == 51695 and carry(v2) == 22115):
        raise RuntimeError(
            'Failed obligation: carry(u2) == 51695 and carry(v2) == 22115'
        )
    if not compose(affine(v2), h2) == compose(h2, affine(u2)):
        raise RuntimeError(
            'Failed obligation: compose(affine(v2), h2) == compose(h2, affine(u2))'
        )
    if not cycle(u2)[0] == min(cycle(u2)) == F(10339, 2617):
        raise RuntimeError(
            'Failed obligation: cycle(u2)[0] == min(cycle(u2)) == F(10339, 2617)'
        )
    if not min(cycle(v2)) == F(4423, 2617):
        raise RuntimeError('Failed obligation: min(cycle(v2)) == F(4423, 2617)')
    if data['max_n'] == 16:
        if not (count == 2205 and len(failures) == 48):
            raise RuntimeError(
                'Failed obligation: count == 2205 and len(failures) == 48'
            )
    result = dict(
        sources=count,
        two_run_failures=failures,
        repaired_example=dict(
            source=u,
            target=v,
            H=[str(x) for x in h],
            source_min='1907/233',
            target_min='919/233',
        ),
        repaired_sparse_failure=dict(
            source=u2,
            target=v2,
            H=[str(x) for x in h2],
            source_min='10339/2617',
            target_min='4423/2617',
        ),
    )
    (root / 'two_run_repair.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        json.dumps(
            dict(
                sources=count,
                sparse_family_failures=len(failures),
                first_failure=failures[0],
                repaired_example=result['repaired_example'],
                repaired_sparse_failure=result['repaired_sparse_failure'],
            ),
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
