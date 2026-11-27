"""Finite support comparison for a same-length, same-exponent block substitution."""

import itertools
import json
from pathlib import Path

from sympy import factorint

from .first_tests import need
from .raw_graphs import cycle_value

ROOT = Path(__file__).resolve().parents[1] / 'output'


def main():
    seen = set()
    out = []
    for blocks in range(1, 5):
        for rr in itertools.product(range(4), repeat=blocks):
            if max(rr) == 0:
                continue
            key = min(rr[i:] + rr[:i] for i in range(blocks))
            if key in seen:
                continue
            seen.add(key)
            w = []
            z = []
            boundaries = []
            for r in rr:
                boundaries.append(len(w))
                w += [1, 2] * r + [2]
                z += [2] if r == 0 else [1, 1] + [2, 1] * (r - 1) + [3]
            need(
                len(w) == len(z) and sum(w) == sum(z), 'same length and exponent total'
            )
            D, C, xs = cycle_value(w, 3, 1)
            if D <= 0:
                continue
            Dz, Cz, zs = cycle_value(z, 3, 1)
            need(Dz == D, 'same conductor')
            need(
                all(zs[i] == (7 * xs[i] + 2) / 9 for i in boundaries),
                'rational block conjugacy',
            )
            P = set().union(*(factorint(x.numerator).keys() for x in xs)) - {2, 3}
            Q = set().union(*(factorint(x.numerator).keys() for x in zs)) - {2, 3}
            new = Q - P - set(factorint(D))
            need(len(new) >= 3, 'at least three new primes in this finite domain')
            out.append(
                dict(
                    blocks=rr,
                    word=w,
                    target=z,
                    D=D,
                    source_states=list(map(str, xs)),
                    target_states=list(map(str, zs)),
                    source_primes=sorted(map(int, P)),
                    target_primes=sorted(map(int, Q)),
                    new_primes=sorted(map(int, new)),
                )
            )
    need(len(out) == 94, 'cyclic block lists up to rotation, not necessarily primitive')
    need(
        out[0]['word'] == [1, 2, 2] and out[0]['target'] == [1, 1, 3],
        'named block witness',
    )
    (ROOT / 'affine_support.json').write_text(json.dumps(out, indent=2))
    print(
        'affine support:',
        len(out),
        'cyclic block lists; all leak at least three primes',
        flush=True,
    )
