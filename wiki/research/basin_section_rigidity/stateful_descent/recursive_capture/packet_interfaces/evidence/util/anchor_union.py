"""Compile all strict-slope packet suppliers at a completed positive anchor.

Positive orbits through v+1 and the indicated finite native classifications
are completed explicitly. Unresolved paths return an unresolved result.
"""

from pathlib import Path
from fractions import Fraction
import json, sys
from balanced_transfers import catalogue

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def forward(x):
    if x % 2:
        return ((3 * x + 1) // 2, 'o')
    if x % 4 == 0:
        return (3 * x // 4, 'u')
    return ((x - 2) // 4, 'p')


def run(v, cap=100000):
    occurrences = {}
    paths = []
    for m in range(v + 2):
        x = m
        word = ''
        f = e = 0
        path = []
        seen = set()
        while True:
            occurrences.setdefault(x, []).append((m, f, e, word))
            path.append(x)
            if x == 0:
                break
            if x in seen or len(path) > cap:
                return dict(v=v, status='unresolved_positive', owner=m, path=path)
            seen.add(x)
            x, ch = forward(x)
            word += ch
            f += ch != 'p'
            e += 1 if ch == 'o' else 2
        paths.append(path)
    M = max(occurrences)
    amax = 0
    while 2 ** (amax + 1) * (3 * v + 2) <= 3 * M + 2:
        amax += 1
    cat = catalogue(amax)
    if cat['unresolved']:
        return dict(
            v=v, status='unresolved_native', amax=amax, missing=cat['unresolved']
        )
    codes = []
    for tr in cat['rows']:
        a, y = (tr['a'], tr['y'])
        z = 2**a * (v + 3) - y - 1
        for m, f, e, word in occurrences.get(z, []):
            if 2 ** (a + e) >= 3**f:
                continue
            tail = ''.join(({'o': 'V', 'u': 'U', 'p': 'P'}[ch] for ch in word[::-1]))
            C = 3**f * m - 2 ** (a + e) * v
            residue = -C * pow(2 ** (a + e), -1, 3**f) % 3**f
            if not v % 3**f == residue:
                raise ValueError(
                    'Exact arithmetic obligation failed: v % 3 ** f == residue'
                )
            threshold = max(1, C // (3**f - 2 ** (a + e)) + 1)
            codes.append(
                dict(
                    transfer=tr,
                    z=z,
                    owner=m,
                    tail=tail,
                    e=e,
                    f=f,
                    numerator=2 ** (a + e),
                    denominator=3**f,
                    constant=C,
                    residue=residue,
                    threshold=threshold,
                    price=str(Fraction(2 ** (a + e), 3**f)),
                )
            )
    out = dict(
        v=v,
        status='complete',
        max_union=M,
        amax=amax,
        positive_paths=paths,
        native_bound=cat['bound'],
        native_maxsteps=cat['maxsteps'],
        codes=codes,
    )
    (HERE / f'anchor_union_{v}.json').write_text(json.dumps(out, indent=2))
    print(
        json.dumps(
            dict(
                v=v,
                status='complete',
                max_union=M,
                amax=amax,
                codes=len(codes),
                examples=codes[:2],
            )
        ),
        flush=True,
    )
    return out


if __name__ == '__main__':
    for v in [int(x) for x in sys.argv[1:]] or [7, 13, 22, 70, 207]:
        result = run(v)
        if result['status'] != 'complete':
            raise ValueError(('Unresolved anchor input', result))
