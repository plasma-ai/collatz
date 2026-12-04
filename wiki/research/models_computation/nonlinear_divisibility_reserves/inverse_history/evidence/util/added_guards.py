"""Exact arithmetic evidence for added guards."""

from pathlib import Path
from tools import Checker


def check(outdir: Path) -> None:
    """Replay exact native arithmetic; finite tests do not prove a global floor."""
    checker = Checker(quiet=True)

    def _require(ok: bool, name: str) -> None:
        if not checker.check(name, ok):
            raise ValueError(name)

    'First tests of the periodic root guard on the two added languages.'
    from itertools import product
    from pathlib import Path
    import json

    def check_language(name, p, qbits, minimum, shift, letters, blocks):
        q = 1 << qbits

        def edge(u):
            _require(u >= minimum, 'u >= minimum')
            possible = [c for c in letters if (p * u + c) % q == 0]
            _require(len(possible) <= 1, 'len(possible) <= 1')
            if not possible:
                return None
            c = possible[0]
            v = (p * u + c) // q
            _require(v > u, 'v > u')
            n = u - shift
            for bit in blocks[c]:
                _require(n > 1 and n % 2 == int(bit), 'n > 1 and n % 2 == int(bit)')
                n = (3 * n + 1) // 2 if n % 2 else n // 2
            _require(n == v - shift, 'n == v - shift')
            return (c, v)

        def history(u):
            B = 0
            while True:
                possible = [
                    (q * u - c) // p
                    for c in letters
                    if (q * u - c) % p == 0 and (q * u - c) // p >= minimum
                ]
                _require(len(possible) <= 1, 'len(possible) <= 1')
                if not possible:
                    return (u, B)
                v = possible[0]
                _require(v < u and edge(v)[1] == u, 'v < u and edge(v)[1] == u')
                u = v
                B += 1

        def affine(word):
            pp = qq = 1
            C = 0
            for c in word:
                C = p * C + c * qq
                pp *= p
                qq *= q
            return (pp, qq, C)

        def F(u, K):
            start = u
            word, pi = ([], [])
            bound = (p.bit_length() * K + (u + 1).bit_length() - 1) // qbits
            while (e := edge(u)) is not None:
                c, v = e
                word.append(c)
                j = pi[-1] if pi else 0
                if pi:
                    while j and word[j] != c:
                        j = pi[j - 1]
                    if word[j] == c:
                        j += 1
                pi.append(j)
                if len(word) - j > K:
                    value, why = (len(word) - 1, 'period_failure')
                    break
                _require(len(word) <= bound, 'len(word) <= bound')
                u = v
            else:
                value, why = (len(word), 'exit')
            _require(value <= bound, 'value <= bound')
            if K <= 3:
                exact = 0
                for ell in range(1, K + 1):
                    for w in product(letters, repeat=ell):
                        pp, qq, C = affine(w)
                        defect = (pp - qq) * start + C
                        _require(defect > 0, 'defect > 0')
                        exact = max(
                            exact, ((defect & -defect).bit_length() - 1) // qbits
                        )
                _require(value == exact, 'value == exact')
            return (value, why)

        w0, w1 = letters
        words = [
            (w0,) * 32,
            (w1,) * 32,
            (w0, w1) * 32,
            tuple((letters[i.bit_count() % 2] for i in range(64))),
        ]
        rows, branches = ([], {'exit': 0, 'period_failure': 0})
        for w in words:
            pp, qq, C = affine(w)
            chosen = -C * pow(pp, -1, qq) % qq
            if chosen < minimum:
                chosen += (minimum - chosen + qq - 1) // qq * qq
            u = chosen
            for c in w:
                cc, v = edge(u)
                _require(cc == c, 'cc == c')
                u = v
            root, _ = history(chosen)
            ts = [root]
            for _ in range(len(w) + 100):
                e = edge(ts[-1])
                if e is None:
                    break
                ts.append(e[1])
            else:
                raise AssertionError('Finite fixture exceeded cap')
            _require(chosen in ts, 'chosen in ts')
            h = root.bit_length()
            for K in (1, 3, h * h):
                L, why = F(root, K)
                values = []
                for B, u in enumerate(ts):
                    _require(history(u) == (root, B), 'history(u) == (root, B)')
                    if why == 'exit':
                        _require(L == len(ts) - 1, 'L == len(ts) - 1')
                        value = 100 * h * h + L - B
                    else:
                        value = max(0, (u**100).bit_length() - 100 * B + 100 * h * h)
                    values.append(value)
                _require(
                    all((a > b for a, b in zip(values, values[1:]))),
                    'all((a > b for a, b in zip(values, values[1:])))',
                )
                branches[why] += len(ts) - 1
                if K == h * h:
                    _require(why == 'exit', "why == 'exit'")
            rows.append(
                {
                    'source': chosen,
                    'root': root,
                    'root_bits': h,
                    'prescribed_length': len(w),
                    'observed_length': len(ts) - 1,
                }
            )
        return {
            'language': name,
            'branch_edge_counts': branches,
            'fixtures': rows,
            'standing': 'Open floor on roots failing their quadratic guard; languages remain separate.',
        }

    results = [
        check_language('9/8', 9, 3, 8, 6, (-1, 1), {-1: '110', 1: '101'}),
        check_language(
            '2187/2048',
            2187,
            11,
            18,
            17,
            (0, 128),
            {0: '11110111000', 128: '11110110100'},
        ),
    ]
    (outdir / 'added_guards.json').write_text(json.dumps(results, indent=2) + '\n')
    print(
        json.dumps(
            [
                {
                    **r,
                    'fixtures': [
                        {k: v for k, v in x.items() if k not in ('root', 'source')}
                        for x in r['fixtures']
                    ],
                }
                for r in results
            ],
            indent=2,
        )
    )
    if checker.finish():
        raise ValueError('failed exact checks')
