"""Exact finite Gaussian, correction, trace, and norm tests."""

from .checks import ck
import json
import math
from fractions import Fraction as F
from math import gcd
from flint import fmpz_poly as Poly, nmod_mat


def gaussian(r, a):
    row = [Poly([1])]
    for n in range(1, r + 1):
        row = [
            (row[h] if h < n else Poly([]))
            + (row[h - 1].left_shift(a * (n - h)) if h else Poly([]))
            for h in range(n + 1)
        ]
    return row


def build_b(j, r, a, b, t):
    return sum(
        (
            v.left_shift(h * (a * j + b)) * (-t) ** h
            for h, v in enumerate(gaussian(r, a))
        ),
        Poly([]),
    )


def make_source(kind, stop):
    p = 1 if kind == 'h3' else 0
    out = [0] * (stop + 1)
    i = 0
    while p <= stop:
        out[p] = 1 << i
        i += 1
        if kind == 'thue':
            p += i + 6 + i.bit_count() % 2
        elif kind == 'h3':
            p += 1 + (i + 2) // 3
        else:
            p += i + 6
    return Poly(out)


def weighted(P, D, absolute=False):
    w = 3**D
    out = 0
    for i in range(D + 1):
        v = int(P[i])
        out += (abs(v) if absolute else v) * w
        w = w // 3 * 2
    return out


def valuation(n):
    return (abs(n) & -abs(n)).bit_length() - 1 if n else None


def exact_tail_order(E, start, cap):
    modulus = 1 << cap
    xi = 2 * pow(3, -1, modulus) % modulus
    val = 0
    for i in range(cap - 1, start - 1, -1):
        val = (val * xi + int(E[i])) % modulus
    val = val * pow(xi, start, modulus) % modulus
    ans = valuation(val)
    ck(ans is not None and ans < cap, 'ans is not None and ans < cap')
    return ans


def case(kind, j):
    r = 5 * j // 8
    if kind == 'h3':
        a, b, t = (3, 3, 8)
        pprev = 1 + 3 * (j - 1) * j // 2 + 3 * (j - 1)
        pj = 1 + 3 * j * (j + 1) // 2 + 3 * j
    else:
        a, b, t = (1, 6, 2)
        source_p = [0]
        for i in range(1, j + 1):
            source_p.append(
                source_p[-1] + i + 6 + (i.bit_count() % 2 if kind == 'thue' else 0)
            )
        pprev, pj = source_p[-2:]
    B = build_b(j, r, a, b, t)
    D = pprev + a * r * (r + 1) // 2
    target = pj + r * (a * j + b)
    cap = target + 8 * j + 100
    src = make_source(kind, cap)
    product = B * src
    A = product.truncate(D + 1)
    first = next((i for i in range(D + 1, cap) if product[i]))
    shift = 0 if kind == 'h3' else 6
    W = exact_tail_order(product, D + 1, cap) + shift
    u, v = (3**shift * weighted(B, D), 2**shift * weighted(A, D))
    P = 3**shift * weighted(B, D, True) + 2**shift * weighted(A, D, True)
    common = gcd(u, v)
    odd = common >> valuation(common)
    L1 = sum((abs(int(vv)) for vv in B))
    ck(u > 0 and v > 0, 'u > 0 and v > 0')
    if kind == 'quadratic':
        ck(first == target, 'first == target')
        ck(W == target + j + r + shift, 'W == target + j + r + shift')
        ck(P < 2**W, 'P < 2 ** W')
    rec = dict(
        kind=kind,
        j=j,
        r=r,
        D=D,
        target=target,
        shift=shift,
        first=first,
        W=W,
        raw_saving=W - math.log2(P),
        odd_content_bits=math.log2(odd),
        saving_with_odd=W - math.log2(P) + math.log2(odd),
        shadow_log2=math.log2(u) - (D + shift) * math.log2(3) - math.log2(L1),
        B_degree=B.degree(),
        correction=[],
    )
    if kind != 'quadratic':
        correction_degrees = {j, 3 * j}
        if kind == 'h3':
            correction_degrees.add({24: 140, 36: 225, 48: 327, 60: 437}[j])
        for H in sorted(correction_degrees):
            newD = D + H
            rows = [
                [int(product[n - i]) % 1000003 for i in range(H + 1)]
                for n in range(newD + 1, target)
            ]
            rank = nmod_mat(rows, 1000003).rank()
            additive = [
                [int(src[n - i]) % 1000003 for i in range(H + 1)]
                for n in range(D + 1, target)
            ]
            add_rank = nmod_mat(additive, 1000003).rank()
            augmented = [
                row + [int(product[n]) % 1000003]
                for n, row in zip(range(D + 1, target), additive)
            ]
            aug_rank = nmod_mat(augmented, 1000003).rank()
            ck(rank == H + 1, 'multiplicative correction has full column rank')
            ck(
                add_rank == H + 1 and aug_rank == H + 2,
                'additive correction is inconsistent over the rationals',
            )
            rec['correction'].append(
                dict(
                    degree=H,
                    newD=newD,
                    rows=len(rows),
                    rank=rank,
                    columns=H + 1,
                    no_nonzero=rank == H + 1,
                    add_rank=add_rank,
                    aug_rank=aug_rank,
                    no_additive=add_rank == H + 1 and aug_rank == H + 2,
                )
            )
        ck(first == D + 1, 'literal perturbed source loses the Gaussian contact')
        ck(P > (1 << W) * odd, 'finite odd dividend does not pay the graph')
    print(json.dumps(rec), flush=True)
    return rec


def finite_shadow():
    xi = F(2, 3)
    for D in range(1, 17):
        for seed in range(1, 6):
            c = [(n * n + 3 * seed * n + seed) % 7 for n in range(D + 1)]
            b = [(n * n + seed * n) % 9 - 4 for n in range(D + 1)]
            ph = Poly(c)
            bp = Poly(b)
            ap = (ph * bp).truncate(D + 1)
            fd = [sum((F(c[n]) * xi**n for n in range(k + 1))) for k in range(D + 1)]
            bv = sum((F(b[i]) * xi**i for i in range(D + 1)))
            av = sum((F(int(ap[i])) * xi**i for i in range(D + 1)))
            boundary = sum(
                (F(b[i]) * xi**i * (fd[D] - fd[D - i]) for i in range(D + 1))
            )
            ck(
                av + seed * bv == bv * (seed + fd[D]) - boundary,
                'av + seed * bv == bv * (seed + fd[D]) - boundary',
            )
    print(json.dumps(dict(kind='finite_shadow_identity', cases=80)), flush=True)


def norm_descent(j):
    """Descent of the a=1,b=4,t=2 multiplier without algebraic floats."""
    r = 5 * j // 8
    Bq = build_b(j, r, 1, 4, 2)
    Dq = (j - 1) * j // 2 + 4 * (j - 1) + r * (r + 1) // 2
    Nq = j * (j + 1) // 2 + 4 * j + r * (j + 4)
    coeff = [0] * (Dq + 1)
    i = 0
    while (p := (i * (i + 1) // 2 + 4 * i)) <= Dq:
        coeff[p] = 1 << i
        i += 1
    Aq = (Bq * Poly(coeff)).truncate(Dq + 1)

    def dec(P, residue):
        return Poly([int(P[k]) for k in range(residue, len(P), 3)])

    b0, b1, b2 = [dec(Bq, i) for i in range(3)]
    norm = b0**3 + (b1**3).left_shift(1) + (b2**3).left_shift(2)
    norm -= 3 * (b0 * b1 * b2).left_shift(1)
    c = [
        b0 * b0 - (b1 * b2).left_shift(1),
        (b2 * b2).left_shift(1) - b0 * b1,
        b1 * b1 - b0 * b2,
    ]

    def inflate(P, residue=0):
        out = [0] * (3 * max(0, P.degree()) + residue + 1)
        for i in range(len(P)):
            out[3 * i + residue] = int(P[i])
        return Poly(out)

    ck(
        Bq * sum((inflate(c[i], i) for i in range(3)), Poly([])) == inflate(norm),
        'Bq * sum((inflate(c[i], i) for i in range(3)), Poly([])) == inflate(norm)',
    )
    a = [dec(Aq + Aq.left_shift(1), i) for i in range(3)]
    numer = (a[0] * c[0] + (a[1] * c[2] + a[2] * c[1]).left_shift(1)).left_shift(1)
    common = norm.gcd(numer)
    norm, numer = (norm // common, numer // common)
    D = max(norm.degree(), numer.degree())
    cap = 2 * D + Nq + 200
    E = norm * make_source('h3', cap) - numer
    first = next((n for n in range(cap) if E[n]))
    W = exact_tail_order(E, 0, cap)
    expected_first = {0: Nq // 3 + 1, 1: (Nq + 5) // 3, 2: (Nq + 10) // 3}[Nq % 3]
    ck(first == expected_first, 'first == expected_first')
    ck(
        W == expected_first + j + r + (3 if Nq % 3 == 1 else 0),
        'W == expected_first + j + r + (3 if Nq % 3 == 1 else 0)',
    )
    u, v = (weighted(norm, D), weighted(numer, D))
    P = weighted(norm, D, True) + weighted(numer, D, True)
    content = gcd(u, v)
    odd = content >> valuation(content)
    ck(u and v, 'u and v')
    ck(common.degree() == 0, 'no nonconstant polynomial gcd at this descent cut')
    ck(
        P > (1 << W) * odd,
        'finite descended graph remains unpaid after the odd dividend',
    )
    print(
        json.dumps(
            dict(
                kind='norm_descent',
                j=j,
                r=r,
                Dq=Dq,
                Nq=Nq,
                D=D,
                first=first,
                W=W,
                common_degree=common.degree(),
                odd_bits=math.log2(odd),
                raw_saving=W - math.log2(P),
                saving_with_odd=W - math.log2(P) + math.log2(odd),
            )
        ),
        flush=True,
    )


def replay():
    finite_shadow()
    left = make_source('h3', 10000)
    right = [0] * 10001
    for i in range(400):
        eq = i * (i + 1) // 2 + 4 * i
        for extra in (0, 1):
            exponent = eq + extra + 3
            if exponent % 3 == 0 and exponent // 3 <= 10000:
                right[exponent // 3] += 1 << i
    ck(left == Poly(right), 'left == Poly(right)')
    for j in (24, 36, 48, 60):
        for kind in ('quadratic', 'thue', 'h3'):
            case(kind, j)
        norm_descent(j)
    norm_descent(25)
