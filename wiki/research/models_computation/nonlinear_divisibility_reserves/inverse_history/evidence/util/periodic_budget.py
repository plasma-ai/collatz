"""Exact arithmetic evidence for periodic budget."""

from pathlib import Path
from tools import Checker


def check(outdir: Path) -> None:
    """Replay exact native arithmetic; finite tests do not prove a global floor."""
    checker = Checker(quiet=True)

    def _require(ok: bool, name: str) -> None:
        if not checker.check(name, ok):
            raise ValueError(name)

    from pathlib import Path
    from itertools import product
    from math import gcd
    import json

    P, Q = (243, 128)
    OUT = outdir

    def affine(word):
        pp = qq = 1
        D = 0
        for d in word:
            D = P * D + d * qq
            pp *= P
            qq *= Q
        return (pp, qq, D)

    def literal(word):
        pp, qq, D = affine(word)
        s = D * pow(pp, -1, qq) % qq
        _require(s > 0, 's > 0')
        ts = [s]
        for d in word:
            t = ts[-1]
            _require((P * t - d) % Q == 0, '(P * t - d) % Q == 0')
            u = (P * t - d) // Q
            _require(u > t, 'u > t')
            n = 36 * t - 5
            for b in '1101110' if d == 8 else '1110110':
                _require(n > 1 and n % 2 == int(b), 'n > 1 and n % 2 == int(b)')
                n = (3 * n + 1) // 2 if n % 2 else n // 2
            _require(n == 36 * u - 5, 'n == 36 * u - 5')
            ts.append(u)
        return (s, ts)

    rows = []
    checked = 0
    for ell in range(1, 7):
        for w in product((8, 9), repeat=ell):
            pp, qq, D = affine(w)
            A = pp - qq
            _require(0 < D < A, '0 < D < A')
            for repetitions in (1, 2, 3, 7, 20):
                s, ts = literal(w * repetitions)
                defect = A * s - D
                _require(
                    defect > 0 and defect % Q ** (ell * repetitions) == 0,
                    'defect > 0 and defect % Q ** (ell * repetitions) == 0',
                )
                _require(
                    A * s >= Q ** (ell * repetitions) + D,
                    'A * s >= Q ** (ell * repetitions) + D',
                )
                checked += 1
                if w in ((8,), (9,), (8, 9), (8, 8, 9)) and repetitions in (2, 20):
                    rows.append(
                        {
                            'word': w,
                            'repetitions': repetitions,
                            'source_bits': s.bit_length(),
                            'length': ell * repetitions,
                            'defect_v2': (defect & -defect).bit_length() - 1,
                        }
                    )
    eps = tuple((i.bit_count() % 2 for i in range(128)))
    word = tuple((9 - e for e in eps))
    s, ts = literal(word)
    maxexp = (0, None)
    for ell in range(1, len(word) // 2 + 1):
        for i in range(len(word) - ell + 1):
            w = word[i : i + ell]
            reps = 1
            while word[i + reps * ell : i + (reps + 1) * ell] == w:
                reps += 1
            if reps > maxexp[0]:
                maxexp = (reps, (i, ell))
    _require(maxexp[0] <= 2, 'maxexp[0] <= 2')
    result = {
        'exact_periodic_size_checks': checked,
        'examples': rows,
        'aperiodic_word_test': {
            'word': 'Thue-Morse epsilon prefix',
            'length': len(word),
            'source': s,
            'source_bits': s.bit_length(),
            'max_integer_power': maxexp,
        },
    }
    (OUT / 'periodic_budget.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        json.dumps(
            {
                **result,
                'aperiodic_word_test': {
                    k: v
                    for k, v in result['aperiodic_word_test'].items()
                    if k != 'source'
                },
            },
            indent=2,
        )
    )
    if checker.finish():
        raise ValueError('failed exact checks')
