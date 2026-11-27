# ruff: noqa: E402
"""Component-separated word kernels and dyadic coupled-branch elimination.

Exact rational arithmetic; every form is evaluated at the one formal source
reconstructed from the ordinary letters, after the full original pullback.
No asymptotic conclusion is drawn from these finite tables.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

from guards import require

ROOT = Path(__file__).resolve().parents[6]
sys.path.insert(
    0, str(ROOT / 'wiki/theory/g1_tower/L3966_periodic_source_quotient/evidence/util')
)
sys.path.insert(
    0, str(ROOT / 'wiki/theory/g1_tower/L3967_mixed_gap_certificates/evidence/util')
)
sys.set_int_max_str_digits(0)
import macro_repair as mr
import macro_theta as mt
import phase_compression as pc
from flint import ctx, fmpq as Q, fmpq_mat

ctx.threads = 1
v2i = pc.qh.jm.lib.candidates.v2
R = Q(2, 3)
P = mt.parameters()
q, zs, cs = (P['q'], P['zs'], P['coeff'])
C7 = R**7
PREFIX = (4, 3, 19)


def tm(i):
    return i.bit_count() % 2


def setup(count, defect):
    f, ds, gs = mr.actual_terms(count, (lambda i: tm(i)) if defect else None)
    E, comps = (0, [])
    for i in range(count):
        E += tm(i) if defect else 0
        row = [R**E * c * q ** (i * (i - 1) // 2) * z**i for c, z in zip(cs, zs)]
        require(sum(row) == f[i], ('component identity', i))
        comps.append(row)
    bits = sum(ds) + sum(gs) - 1
    s = pc.qh.source_residue(ds, gs, bits)
    return (f, comps, s, bits)


def kernel(rows):
    """Unique kernel vector with b_0=1 of a 2n x (2n+1) system."""
    N = len(rows)
    A = fmpq_mat(N, N, [rows[r][j + 1] for r in range(N) for j in range(N)])
    y = fmpq_mat(N, 1, [-rows[r][0] for r in range(N)])
    x = A.solve(y)
    return [Q(1)] + [x[i, 0] for i in range(N)]


def price(B, A, s, bits, label):
    """Form B*Phi-A at the bank source s=-1-C7*Phi, then the fixed prefix."""
    pair = [B, B + C7 * A]
    den = math.lcm(*(int(x.q) for x in pair))
    raw = [int(x * den) for x in pair]
    g = math.gcd(*raw)
    raw = [x // g for x in raw]
    val = (raw[0] * s + raw[1]) % (1 << bits)
    require(val, 'zero value at precision')
    H = v2i(val)
    require(H < bits - 64, 'precision guard')
    out = dict(
        label=label,
        H=H,
        bits=math.log2(abs(raw[0]) + abs(raw[1])),
        gcd_bits=math.log2(g) if g > 1 else 0.0,
        root_negative=Q(-raw[1], raw[0]) < 0,
    )
    out['gain'] = H - out['bits']
    T, o, b0 = PREFIX
    op = [3**o * raw[0], b0 * raw[0] + 2**T * raw[1]]
    g2 = math.gcd(*op)
    op = [x // g2 for x in op]
    M = (2**T * s - b0) * pow(3**o, -1, 1 << bits) % (1 << bits)
    val2 = (op[0] * M + op[1]) % (1 << bits)
    H2 = v2i(val2)
    out['prefix_H'] = H2
    out['prefix_gain'] = H2 - math.log2(abs(op[0]) + abs(op[1]))
    out['prefix_root_negative'] = Q(-op[1], op[0]) < 0
    out['exact_gain_negative'] = abs(op[0]) + abs(op[1]) > 1 << H2
    out['exact_gain_positive'] = abs(op[0]) + abs(op[1]) < 1 << H2
    return out


def csk_interleaved(n, m, data):
    f, comps, s, bits = data
    rows = [
        [comps[k - j][u] for j in range(2 * n + 1)]
        for u in range(2)
        for k in range(m + 1, m + n + 1)
    ]
    b = kernel(rows)
    for k in range(m + 1, m + n + 1):
        require(
            sum((b[j] * f[k - j] for j in range(2 * n + 1))) == 0,
            'sum((b[j] * f[k - j] for j in range(2 * n + 1))) == 0',
        )
    first = sum((b[j] * f[m + n + 1 - j] for j in range(2 * n + 1)))
    require(first != 0, 'first != 0')
    B = sum(b)
    A = sum((b[j] * sum(f[: m - j + 1]) for j in range(2 * n + 1)))
    out = price(B, A, s, bits, f'csk n{n} m{m}')
    out['first_tail_v2'] = pc.qh.jm.v2q(first) + 7
    return out


def coupled_branches(order, nb, cut, data):
    """Dyadic branches i=order*l+rho; per-branch component kernels; common B."""
    f, comps, s, bits = data
    total = Q(0)
    parts = []
    for rho in range(order):
        idx = lambda l: order * l + rho
        mr_ = (cut - rho) // order
        require(mr_ >= 2 * nb, 'mr_ >= 2 * nb')
        rows = [
            [comps[idx(K - j)][u] for j in range(2 * nb + 1)]
            for u in range(2)
            for K in range(mr_ + 1, mr_ + nb + 1)
        ]
        b = kernel(rows)
        for K in range(mr_ + 1, mr_ + nb + 1):
            require(
                sum((b[j] * f[idx(K - j)] for j in range(2 * nb + 1))) == 0,
                'sum((b[j] * f[idx(K - j)] for j in range(2 * nb + 1))) == 0',
            )
        Bb = sum(b)
        Ab = sum(
            (
                b[j] * sum((f[idx(l)] for l in range(mr_ - j + 1)))
                for j in range(2 * nb + 1)
            )
        )
        total += Ab / Bb
        parts.append(
            dict(
                rho=rho,
                cut=mr_,
                sum_bits=math.log2(abs(int(Bb.p))) + math.log2(int(Bb.q)),
            )
        )
    out = price(Q(1), total, s, bits, f'branch order{order} nb{nb} cut{cut}')
    out['branches'] = parts
    return out


def truncation(m, data):
    f, comps, s, bits = data
    return price(Q(1), sum(f[:m]), s, bits, f'truncation m{m}')
