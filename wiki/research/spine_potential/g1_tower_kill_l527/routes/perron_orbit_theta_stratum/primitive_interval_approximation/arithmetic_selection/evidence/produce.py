"""Optional graph-lattice discovery for the normalized window kernel.

Run from the repository root using uv run --no-sync python with this path,
--length 512, and --output pointing into evidence/output or explicit scratch.
Python integers and python-flint are used, on one thread. The retained
512-run construction took about eight minutes; main.py verifies its exact
certificate without repeating lattice reduction. The reported ranks,
functional values and heights are diagnostics, not a uniform theorem.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from math import gcd
from pathlib import Path

from flint import ctx, fmpz_mat, nmod_mat

ctx.threads = 1
EVIDENCE = Path(__file__).resolve().parent
INHERITED = EVIDENCE.parents[1] / 'evidence'
SPEC = importlib.util.spec_from_file_location(
    'window_packet',
    INHERITED / 'main.py',
)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('cannot load the interval approximation evidence')
packet = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(packet)


def window(bits: list[int]) -> tuple[list[list[int]], list[int], list[int]]:
    """Return the exact normalized matrix, coefficients and column scales."""
    m = len(bits)
    ell = 5 * m // 8
    if m < 8 or set(bits) - {0, 1}:
        raise ValueError('need at least eight binary choices')
    c = [*packet.prefix(bits), 1 << sum(bits)]
    scales = [c[ell + 1] // c[ell + 1 - j] for j in range(ell + 1)]
    a = [
        [c[ell + 1 + h - j] // c[ell + 1 - j] for j in range(ell + 1)]
        for h in range(m - ell - 1)
    ]
    return a, c, scales


def reconstruct(
    w: list[int], c: list[int], scales: list[int]
) -> tuple[list[int], list[int]]:
    """Keep common z-powers, but remove joint integer content."""
    q = [s * x for s, x in zip(scales, w)]
    p = [sum(q[j] * c[n - j] for j in range(n + 1)) for n in range(len(w))]
    content = gcd(*(p + q))
    if content == 0:
        raise ValueError('zero coefficient vector')
    p, q = [x // content for x in p], [x // content for x in q]
    while p and p[-1] == 0:
        p.pop()
    while q and q[-1] == 0:
        q.pop()
    return p, q


def construct(bits: list[int], depth: int = 16) -> dict:
    """Try a full short span, then select by the top coefficient modulo 3^d."""
    a, c, scales = window(bits)
    m, u, r = len(bits), len(scales), len(a)
    ell = u - 1
    scale = 1 << (3 * m)
    graph = [
        [int(i == j) for j in range(u)] + [scale * a[h][i] for h in range(r)]
        for i in range(u)
    ]
    reduced = fmpz_mat(graph).lll()
    rows = [
        [int(reduced[i, j]) for j in range(u)]
        for i in range(u)
        if all(reduced[i, j] == 0 for j in range(u, u + r))
    ]
    if not rows:
        raise ValueError('no exact kernel row found')
    am, span = fmpz_mat(a), fmpz_mat(rows)
    if not (am * span.transpose()).is_zero():
        raise ValueError('kernel check failed')
    f = [bits[ell - j] for j in range(u)]
    modulus = 3**depth
    good = [w for w in rows if sum(x * y for x, y in zip(w, f)) % modulus]
    units = [w for w in rows if sum(x * y for x, y in zip(w, f)) % 3]
    info = {
        'length': m,
        'degree_bound': ell,
        'bits': ''.join(map(str, bits)),
        'span_rank': span.rank(),
        'kernel_dimension': u - am.rank(),
        'span_rank_mod3': nmod_mat(rows, 3).rank(),
        'max_W_bits': max(abs(x).bit_length() for row in rows for x in row),
        'number_top_unit_rows': len(units),
        'number_depth_test_rows': len(good),
        'spanning_rows': rows,
    }
    if good:
        # Prefer a unit when available. This reproduces the retained 512 row.
        choices = units or good
        w = min(choices, key=lambda row: (max(abs(x) for x in row), row))
        p, q = reconstruct(w, c, scales)
        info.update(
            W=w,
            P=p,
            Q=q,
            selected_bits=max(abs(x).bit_length() for x in p + q),
            top_v3=packet.vprime(p[-1], 3),
        )
    return info


def main() -> None:
    """Construct and retain a diagnostic candidate at the explicit output path."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--length', type=int, required=True)
    parser.add_argument('--depth', type=int, default=16)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    records = json.loads((INHERITED / 'assets/witnesses.json').read_text())
    source = next(
        row for row in records['plateau_rows'] if row['label'] == 'changing_bias'
    )
    if not 8 <= args.length <= len(source['bits']) or args.depth < 1:
        raise ValueError('requested length or depth is outside the declared input')
    bits = list(map(int, source['bits'][: args.length]))
    result = construct(bits, args.depth)
    args.output.write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print(
        {
            k: v
            for k, v in result.items()
            if k not in ('W', 'P', 'Q', 'bits', 'spanning_rows')
        }
    )


if __name__ == '__main__':
    main()
