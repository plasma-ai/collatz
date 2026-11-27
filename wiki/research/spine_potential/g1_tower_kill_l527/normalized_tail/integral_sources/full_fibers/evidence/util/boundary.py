"""Boundary: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from fractions import Fraction
from math import comb, gcd, log2
from flint import fmpz_mat
from source import conv, pair_record, reset_source, orbit_source, v2, guaranteed_order
from degree_update import raw_kernel, weighted_graph
from prefix_filter import source, rowlist


def setup(kind, count):
    if kind in ('ramp4', 'thue'):
        d = 1
        c = reset_source(
            'ramp' if kind == 'ramp4' else 'persistent',
            4 if kind == 'ramp4' else 1,
            d,
            count,
        )
        return (c, (0, 0, d, [0], None), 1)
    if kind == 'seed27':
        c, pre = source('seed27', 26, count)
        return (c, pre, 1)
    if kind in ('seed7', 'cycle1'):
        Y = 8 if kind == 'seed7' else 2
        d = v2(Y)
        return (orbit_source(Y - 1, count + d)[d : d + count], (0, 0, d, [0], Y), 1)
    if kind == 'minuscycle':
        c = [0] * count
        for j in range((count + 1) // 2):
            c[2 * j] = 2**j
        return (c, (0, 0, 2, [0], 4), -1)
    if kind == 'five_cycle':
        c = [0] * count
        for j in range((count + 1) // 2):
            c[2 * j] = 7 * 8**j
        return (c, (0, 0, 2, [0], 4), 1)
    raise ValueError(kind)


def jet_row(c, D, r, bits):
    mod = 2**bits
    require(v2(1 + sum(c)) >= bits, 'boundary: exact obligation 49')
    phi = [
        sum((comb(j, k) * a for j, a in enumerate(c) if a and j >= k)) % mod
        for k in range(r + 1)
    ]
    out = []
    for i in range(D + 1):
        full = sum((comb(i, k) * phi[r - k] for k in range(min(i, r) + 1)))
        trunc = sum((comb(j, r) * c[j - i] for j in range(max(i, r), D + 1)))
        out.append((full - trunc) % mod)
    return out


def impose(K, functional, bits):
    rank = K.nrows()
    values = K * fmpz_mat([[a] for a in functional])
    modulus = 2**bits
    divisor = gcd(modulus, *(int(a) for a in values))
    index = modulus // divisor
    if index == 1:
        return (K, 0)
    C = fmpz_mat([[int(values[i, 0])] for i in range(rank)] + [[-modulus]])
    H, U = C.hnf(transform=True)
    require(U * C == H and abs(int(U.det())) == 1, 'boundary: exact obligation 70')
    indices = [i for i in range(rank + 1) if H[i, 0] == 0]
    T = fmpz_mat([[int(U[i, j]) for j in range(rank)] for i in indices])
    require(abs(int(T.det())) == index, 'boundary: exact obligation 73')
    out = T * K
    require(
        all((int(v) % modulus == 0 for v in out * fmpz_mat([[a] for a in functional]))),
        'boundary: exact obligation 75',
    )
    return (out, index.bit_length() - 1)


def summarize(K, c, D, L, pre, sign, kind):
    if kind == 'five_cycle':
        n = D + 2
        weights = [2**j * 5 ** (n - j) for j in range(n + 1)]
        rows = []
        for B in rowlist(K):
            A = conv(B, c, D + 1)
            C = [0, 0] + A
            rows.append(
                [B[j] * weights[j] if j <= D else 0 for j in range(n + 1)]
                + [C[j] * weights[j] for j in range(n + 1)]
            )
        G = fmpz_mat(rows)
    else:
        G = weighted_graph(K, c, D, pre)
    Gr, U = G.lll(transform=True)
    require(U * G == Gr and abs(int(U.det())) == 1, 'boundary: exact obligation 94')
    recs = []
    roots = 0
    for B in rowlist(U * K):
        if kind == 'five_cycle':
            A = conv(B, c, D + 1)
            w = [2**j * 5 ** (D - j) for j in range(D + 1)]
            u = 25 * sum((x * y for x, y in zip(B, w)))
            v = 4 * sum((x * y for x, y in zip(A, w)))
            require(not any(conv(B, c, L)[D + 1 :]), 'boundary: exact obligation 103')
            g = gcd(u, v)
            if not g:
                continue
            V = 2 + guaranteed_order(B, c, L) - v2(g)
            cost = 25 * sum((abs(x) * y for x, y in zip(B, w))) + 4 * sum(
                (abs(x) * y for x, y in zip(A, w))
            )
            value = (4 * u + v) // g
            roots += int(value == 0)
            if value:
                require(
                    v2(value) >= V and Fraction(2) ** V * g <= 4 * cost,
                    'boundary: exact obligation 112',
                )
            recs.append(
                dict(
                    image=[u // g, v // g],
                    V=V,
                    gcd=str(g),
                    raw_cost=str(cost),
                    paid_margin=round(V - log2(cost) + log2(g), 6),
                    A=A,
                    B=B,
                )
            )
            continue
        safe = pre if sign == 1 else (*pre[:-1], None)
        rec = pair_record(B, c, D, L, pre[2], safe)
        if rec['zero_image']:
            continue
        if pre[-1] is not None:
            u, v = rec['image']
            val = u * pre[-1] + sign * v
            roots += int(val == 0)
            if val:
                require(v2(val) >= rec['V'], 'boundary: exact obligation 125')
                require(
                    Fraction(2) ** rec['V'] * int(rec['gcd'])
                    <= max(1, pre[-1]) * int(rec['raw_cost']),
                    'boundary: exact obligation 126',
                )
        recs.append(rec)
    selected = []
    for rec in sorted(recs, key=lambda r: -r['paid_margin']):
        if (
            not selected
            or rec['image'][0] * selected[0]['image'][1]
            != rec['image'][1] * selected[0]['image'][0]
        ):
            selected.append(rec)
        if len(selected) == 2:
            break
    return dict(
        image_rank=len(selected),
        pair_margin=min((r['paid_margin'] for r in selected))
        if len(selected) == 2
        else None,
        actual_root_rows=roots,
        selected=selected,
    )


def run_case(kind, D, L, jets, bits):
    count = max(20 * D + 500, 10 * bits * bits + 100)
    c, pre, sign = setup(kind, count)
    K = raw_kernel(c, D, L)
    initial_rank = K.nrows()
    indices = []
    for r in range(jets):
        K, ib = impose(K, jet_row(c, D, r, bits), bits)
        indices.append(ib)
    require(K.nrows() == initial_rank, 'boundary: exact obligation 147')
    res = summarize(K, c, D, L, pre, sign, kind)
    return dict(
        kind=kind,
        D=D,
        L=L,
        jets=jets,
        bits=bits,
        rank=initial_rank,
        index_bits=indices,
        total_index_bits=sum(indices),
        **res,
    )
