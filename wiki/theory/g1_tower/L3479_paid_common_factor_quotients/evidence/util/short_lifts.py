"""Check finite supported-line failures and two evaluated directions.

Full check: n=4,6,8,10, s=0 and floor(n/5), all consecutive supports,
on zero, prefix-flip and interior-flip tapes; two evaluated directions
at n=10,s=0,2; exact full-one-norm minima outside a chosen evaluated
line at n=10,s=2; actual geometric controls for three maps.
--quick checks the supported cases at n=4 and the geometric controls.

Uses Python integers, python-flint rationals and checked lattice helpers
in the adjacent evidence/main.py. Default runtime is about three minutes.
It reads no scratch files or cached bases. Finite checks prove no cofinal
price theorem. Run with uv run --no-sync python followed by this path.
"""

from __future__ import annotations

import importlib.util
import json
import math
import time
from collections.abc import Callable, Sequence
from pathlib import Path

from flint import fmpq, fmpz_mat

spec = importlib.util.spec_from_file_location(
    'paid_quotient', Path(__file__).resolve().parents[1] / 'main.py'
)
lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lib)


def source(
    n: int, tape: str, s: int
) -> tuple[Callable[[int], int], list[fmpq], list[int], int]:
    """Reconstruct the complete binary source and known-content-removed weights."""
    bits = [
        int(tape == 'prefix' and k >= n // 2)
        or int(tape == 'central' and k >= 3 * n)
        or int(tape == 'alternating' and k % 2)
        for k in range(6 * n + 10)
    ]
    D = [0]
    for bit in bits:
        D.append(D[-1] + bit)
    a = lambda k: 18 * k * k + k + 3 * D[k]
    b = lambda k: 29 * k * (k - 1) // 2 + 32 * k + 2 * D[k + 1] + 2
    c = lambda j: (
        36 * (4 * n * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2) + 19 * j + 21 * (j // 2)
    )
    h = [
        fmpq(
            2 ** a(k)
            * (3 ** (14 * k + 2 * bits[k] + 2) - 2 ** (21 * k + 3 * bits[k] + 3)),
            3 ** b(k),
        )
        for k in range(6 * n + 6)
    ]
    C = 2 ** c(s) * 3 ** (b(2 * n + s - 1) - b(2 * n - 1))
    W = [2 ** c(j + s) * 3 ** b(4 * n - 1 - j) // C for j in range(2 * n - s + 1)]
    E = 414 * n * n - 10 * n + 3 * D[3 * n] + a(3 * n + s) - a(3 * n) - c(s)
    return (a, h, W, E)


def matrix(
    h: list[fmpq], W: list[int], rows: Sequence[int], support: Sequence[int]
) -> list[list[int]]:
    """Clear and primitively normalize the specified contact rows."""
    out = []
    for k in rows:
        rat = [W[j] * h[k - j] for j in support]
        den = math.lcm(*(int(x.q) for x in rat))
        ints = [int(x * den) for x in rat]
        g = math.gcd(*ints)
        out.append([x // g for x in ints])
    return out


def pair(
    n: int, s: int, h: list[fmpq], W: list[int], u: list[int]
) -> tuple[list[int], list[int], dict]:
    """Reconstruct the full integral pair and its exact finite statistics."""
    q = [w * x for w, x in zip(W, u)]
    p = lib.prefix(q, h, 4 * n - s)
    lib.ck(
        all(lib.coefficient(q, h, k) == 0 for k in range(4 * n - s, 5 * n)),
        'short-lift invariant: all((lib.coefficient(q, h, k) == 0 for k in range(4 * n - s, 5 * n)))',
    )
    norm = sum(map(abs, q + p))
    tails = [lib.coefficient(q, h, 5 * n + t) for t in range(3)]
    vals = [lib.v2(x) for x in tails]
    bound = fmpq(100, 99) * sum(abs(q[j]) * h[5 * n - j] for j in range(len(q)))
    g = math.gcd(*q + p)
    return (
        q,
        p,
        {
            'full_norm_bits': norm.bit_length(),
            'u_norm_bits': sum(map(abs, u)).bit_length(),
            'tail_v2': vals,
            'actual_gain_lower': vals[0] - norm.bit_length(),
            'pair_content_bits': g.bit_length(),
            'pair_content_v2': lib.v2(g),
            'primitive_gain_lower': vals[0] - lib.v2(g) - (norm // g).bit_length(),
            'real_certificate': 3 * abs(sum(q)) > bound,
            'Q_zero': sum(q) == 0,
            'P_zero': sum(p) == 0,
        },
    )


def supported(n: int, s: int, tape: str) -> dict:
    """Check every consecutive rank-one support for this quotient."""
    tick = time.monotonic()
    a, h, W, E = source(n, tape, s)
    count = n + s
    out = []
    for start in range(n - 2 * s + 1):
        S = list(range(start, start + count + 1))
        rows = matrix(h, W, range(4 * n - s, 5 * n), S)
        minors = []
        for omit in range(count + 1):
            minors.append(
                (-1) ** omit
                * int(
                    fmpz_mat(
                        [[x for j, x in enumerate(row) if j != omit] for row in rows]
                    ).det()
                )
            )
        g = math.gcd(*minors)
        lib.ck(g, 'short-lift invariant: g')
        v = [x // g for x in minors]
        lib.ck(math.gcd(*v) == 1, 'short-lift invariant: math.gcd(*v) == 1')
        lib.ck(
            all(sum((x * y for x, y in zip(row, v))) == 0 for row in rows),
            'short-lift invariant: all((sum((x * y for x, y in zip(row, v))) == 0 for row in rows))',
        )
        u = [0] * len(W)
        for j, x in zip(S, v):
            u[j] = x
        _q, _p, r = pair(n, s, h, W, u)
        lib.ck(
            all(
                r['tail_v2'][t] - r['tail_v2'][0]
                == a(5 * n + t - S[-1]) - a(5 * n - S[-1])
                for t in range(3)
            ),
            "short-lift invariant: all((r['tail_v2'][t] - r['tail_v2'][0] == a(5 * n + t - S[-1]) - a(5 * n - S[-1]) for t in range(3)))",
        )
        r.update(start=start, E=E, certified_gain_lower=E - r['full_norm_bits'])
        out.append(r)
    return {
        'mode': 'supported',
        'n': n,
        's': s,
        'tape': tape,
        'rows': out,
        'seconds': time.monotonic() - tick,
    }


def evaluated(n: int, s: int, tape: str) -> dict:
    """Find two independent evaluated pairs in the complete paid lattice."""
    tick = time.monotonic()
    _a, h, W, E = source(n, tape, s)
    rows = matrix(h, W, range(4 * n - s, 5 * n), range(len(W)))
    B = lib.reduce_paid(lib.kernel(rows), W)
    lib.ck(len(B) == n + 1 - 2 * s, 'short-lift invariant: len(B) == n + 1 - 2 * s')
    qp = []
    out = []
    for u in B:
        q, p, r = pair(n, s, h, W, u)
        r.update(E=E, certified_gain_lower=E - r['full_norm_bits'])
        qp.append((q, p))
        out.append(r)
    order = sorted(range(len(B)), key=lambda i: out[i]['full_norm_bits'])
    first = next(i for i in order if sum(qp[i][0]) or sum(qp[i][1]))
    q0, p0 = map(sum, qp[first])
    outside = [i for i in order if q0 * sum(qp[i][1]) - p0 * sum(qp[i][0])]
    second = outside[0]
    return {
        'mode': 'evaluated',
        'n': n,
        's': s,
        'tape': tape,
        'E': E,
        'rows': out,
        'first': first,
        'second': second,
        'pair_gain_lower': min(
            out[first]['certified_gain_lower'], out[second]['certified_gain_lower']
        ),
        'seconds': time.monotonic() - tick,
    }


def controls() -> dict:
    """Check geometric sources of the three specified actual cycles."""
    out = []
    for name, c, a, period, odds in [
        ('3x+1', 1, 3, 2, [0]),
        ('3x-1', -1, 3, 1, [0]),
        ('5x+1', 1, 5, 5, [0, 1]),
    ]:
        r = fmpq(2**period, a ** len(odds))
        prefix = sum(
            (fmpq(c * 2**j, a ** (i + 1)) for i, j in enumerate(odds)), fmpq(0)
        )
        lib.ck(prefix / (1 - r) == -1, 'short-lift invariant: prefix / (1 - r) == -1')
        h = [prefix * r**k for k in range(30)]
        lib.ck(
            all(h[k + 1] / h[k] == r for k in range(29)),
            'short-lift invariant: all((h[k + 1] / h[k] == r for k in range(29)))',
        )
        A = matrix(h, [1, 1], range(8, 9), [0, 1])[0]
        u = [A[1], -A[0]]
        lib.ck(math.gcd(*u) == 1, 'short-lift invariant: math.gcd(*u) == 1')
        lib.ck(
            all(lib.coefficient(u, h, k) == 0 for k in range(1, 29)),
            'short-lift invariant: all((lib.coefficient(u, h, k) == 0 for k in range(1, 29)))',
        )
        lib.ck(
            fmpz_mat(matrix(h, [1] * 6, range(8, 12), range(6))).rank() == 1,
            'short-lift invariant: fmpz_mat(matrix(h, [1] * 6, range(8, 12), range(6))).rank() == 1',
        )
        out.append({'control': name, 'bank': -1, 'rank': 1, 'all_tail_zero': True})
    return {'mode': 'controls', 'rows': out}


def minimum(n: int, s: int, tape: str) -> dict:
    """Enumerate the exact full one-norm minimum off one evaluation line.

    Exact Gram--Schmidt bounds in Q's Euclidean norm enclose every pair
    whose full one-norm could improve the current answer. A node cap leaves
    the minimum explicitly uncertified instead of asserting completeness.
    """
    tick = time.monotonic()
    _a, h, W, E = source(n, tape, s)
    rows = matrix(h, W, range(4 * n - s, 5 * n), range(len(W)))
    B = lib.reduce_paid(lib.kernel(rows), W)
    qp = [pair(n, s, h, W, u)[:2] for u in B]
    rank = len(qp)
    order = sorted(range(rank), key=lambda i: sum(map(abs, qp[i][0] + qp[i][1])))
    first = next(i for i in order if sum(qp[i][0]) or sum(qp[i][1]))
    q0, p0 = map(sum, qp[first])
    w = [q0 * sum(p) - p0 * sum(q) for q, p in qp]
    second = next(i for i in order if w[i])
    best = sum(map(abs, qp[second][0] + qp[second][1]))
    best_z = [int(i == second) for i in range(rank)]
    G = [
        [fmpq(sum((x * y for x, y in zip(qp[i][0], qp[j][0])))) for j in range(rank)]
        for i in range(rank)
    ]
    L = [[fmpq(int(i == j)) for j in range(rank)] for i in range(rank)]
    D = []
    for i in range(rank):
        for j in range(i):
            L[i][j] = (G[i][j] - sum(L[i][k] * L[j][k] * D[k] for k in range(j))) / D[j]
        D.append(G[i][i] - sum(L[i][k] ** 2 * D[k] for k in range(i)))
        lib.ck(D[-1] > 0, 'short-lift invariant: D[-1] > 0')
    lib.ck(
        all(
            G[i][j] == sum(L[i][k] * L[j][k] * D[k] for k in range(rank))
            for i in range(rank)
            for j in range(rank)
        ),
        'short-lift invariant: all((G[i][j] == sum((L[i][k] * L[j][k] * D[k] for k in range(rank))) for i in range(rank) for j in range(rank)))',
    )
    z = [0] * rank
    nodes = 0

    def recurse(i: int, used: fmpq) -> None:
        nonlocal best, best_z, nodes
        nodes += 1
        if nodes > 200000:
            raise RuntimeError('enumeration node cap')
        if i < 0:
            if not sum((x * y for x, y in zip(z, w))):
                return
            q = lib.combine(z, [q for q, p in qp])
            p = lib.combine(z, [p for q, p in qp])
            value = sum(map(abs, q + p))
            if value < best:
                best, best_z = (value, z[:])
            return
        remaining = fmpq(best**2) - used
        if remaining <= 0:
            return
        center = -sum((L[j][i] * z[j] for j in range(i + 1, rank)), fmpq(0))
        ratio = remaining / D[i]
        rad = math.isqrt(int(ratio.p) // int(ratio.q)) + 1
        mid = int(center.p) // int(center.q)
        for value in sorted(
            range(mid - rad - 1, mid + rad + 2), key=lambda t: abs(fmpq(t) - center)
        ):
            term = D[i] * (value - center) ** 2
            if term + used < best**2:
                z[i] = value
                recurse(i - 1, used + term)
        z[i] = 0

    complete = True
    try:
        recurse(rank - 1, fmpq(0))
    except RuntimeError:
        complete = False
    lib.ck(
        sum((x * y for x, y in zip(best_z, w))),
        'short-lift invariant: sum((x * y for x, y in zip(best_z, w)))',
    )
    return {
        'mode': 'minimum',
        'n': n,
        's': s,
        'tape': tape,
        'E': E,
        'rank': rank,
        'exact_minimum_certified': complete,
        'nodes': nodes,
        'first_full_norm_bits': sum(map(abs, qp[first][0] + qp[first][1])).bit_length(),
        'minimum_full_norm_bits': best.bit_length(),
        'gain_lower': E - best.bit_length(),
        'minimizer': best_z,
        'seconds': time.monotonic() - tick,
    }


def run(quick: bool = False) -> int:
    """Execute the stated finite obligations; limit exhaustion is failure."""
    expected = {
        (4, 0): (-642, -644, -753),
        (6, 0): (-1950, -1944, -2371),
        (6, 1): (-2769, -2772, -3482),
        (8, 0): (-4296, -4300, -5319),
        (8, 1): (-5649, -5654, -7156),
        (10, 0): (-7931, -7937, -9849),
        (10, 2): (-12561, -12567, -16032),
    }
    for n in [4] if quick else [4, 6, 8, 10]:
        for tape_index, tape in enumerate(('zero', 'prefix', 'central')):
            for s in sorted({0, n // 5}):
                result = supported(n, s, tape)
                rows = result['rows']
                lib.ck(len(rows) == n - 2 * s + 1, 'every consecutive support checked')
                lib.ck(
                    max(r['actual_gain_lower'] for r in rows)
                    == expected[n, s][tape_index],
                    'exact best supported gain table',
                )
                lib.ck(
                    all(r['primitive_gain_lower'] + 1 < 0 for r in rows),
                    'all supported lines remain too costly after total content removal',
                )
                print(json.dumps(result), flush=True)
    print(json.dumps(controls()), flush=True)
    if not quick:
        for tape in ('zero', 'central'):
            for s in (0, 2):
                result = evaluated(10, s, tape)
                lower = {
                    (0, 'zero'): 2704,
                    (0, 'central'): 2510,
                    (2, 'zero'): 2219,
                    (2, 'central'): 1714,
                }[s, tape]
                lib.ck(
                    result['pair_gain_lower'] >= lower,
                    'two independent evaluated lifts are paid',
                )
                print(json.dumps(result), flush=True)
            result = minimum(10, 2, tape)
            lib.ck(
                result['exact_minimum_certified'], 'outside-line enumeration completed'
            )
            lib.ck(result['rank'] == 7, 'enumeration uses the full quotient lattice')
            lib.ck(
                result['minimum_full_norm_bits']
                == (38484 if tape == 'zero' else 38995),
                'exact outside-line minimum bit length',
            )
            lib.ck(
                result['gain_lower'] >= (2219 if tape == 'zero' else 1714),
                'outside-line minimum has the claimed gain',
            )
            print(json.dumps(result), flush=True)
    return lib.CHECKER.finish()


def main() -> int:
    """Run the standalone finite replay with the common evidence arguments."""
    from tools import evidence_parser

    return run(evidence_parser(__doc__).parse_args().quick)


if __name__ == '__main__':
    raise SystemExit(main())
