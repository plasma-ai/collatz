"""Nonstationary odd-power alignment and the common-endpoint control."""

import math
import random
from fractions import Fraction
from pathlib import Path
from flint import fmpz_mat
from .common import need, rank_mod, valuation

HERE = Path(__file__).resolve().parent


def literal(seed, length, multiplier=3, sign=1):
    xs, eps = ([seed], [])
    for _ in range(length):
        bit = xs[-1] % 2
        eps.append(bit)
        xs.append((multiplier * xs[-1] + sign) // 2 if bit else xs[-1] // 2)
    zs = [(multiplier - 2) * x + sign for x in xs]
    need(
        all(
            (
                2 * zs[j + 1] == (multiplier if bit else 1) * zs[j] + sign * (1 - bit)
                for j, bit in enumerate(eps)
            )
        ),
        "literal affine clock",
    )
    return (xs, zs, eps)


def prefix_data(eps, multiplier=3, sign=1):
    odd, E = ([0], [0])
    for j, bit in enumerate(eps):
        odd.append(odd[-1] + bit)
        E.append(multiplier * E[-1] if bit else E[-1] + sign * 2**j)
    return (odd, E)


def synchronized(
    eps, starts, m, stride=1, multiplier=3, sign=1, seed=None, clock="max"
):
    length = max(starts) + (m + 1) * stride
    need(len(eps) >= length, "alignment word includes next column")
    odd, Eprefix = prefix_data(eps, multiplier, sign)
    O = [[odd[t + s * stride] - odd[t] for s in range(m + 2)] for t in starts]
    omega = (
        [max((O[i][s] for i in range(len(starts)))) for s in range(m + 2)]
        if clock == "max"
        else [odd[s * stride] for s in range(m + 2)]
    )
    lam = [
        [Fraction(multiplier) ** (omega[s] - O[i][s]) for s in range(m + 2)]
        for i in range(len(starts))
    ]
    commonP = [multiplier ** (omega[s + 1] - omega[s]) for s in range(m + 1)]
    Q = 2**stride
    localE = []
    for t in starts:
        arr = []
        for s in range(m + 1):
            a = t + s * stride
            _, dep = prefix_data(eps[a : a + stride], multiplier, sign)
            arr.append(dep[-1])
        localE.append(arr)
    rawcols = [
        [lam[i][s + 1] * localE[i][s] for i in range(len(starts))] + [Q - commonP[s]]
        for s in range(m + 1)
    ]
    clear = [math.lcm(*(Fraction(v).denominator for v in col)) for col in rawcols]
    need(all((c % 2 for c in clear)), "only odd column denominators cleared")
    cols = [[int(c * v) for v in col] for c, col in zip(clear, rawcols)]
    need(
        all(
            (
                lam[i][s] <= multiplier ** max(starts)
                for i in range(len(starts))
                for s in range(m + 2)
            )
        ),
        "overlap spread bound",
    )
    if stride == 1:
        for s in range(m + 1):
            need(
                [x % 2 for x in cols[s]]
                == [(1 - eps[t + s]) % 2 for t in starts] + [1],
                "mod-two parity matrix",
            )
            if clock == "max" and commonP[s] == multiplier:
                need(
                    all((cols[s][i] % multiplier == 0 for i in range(len(starts)))),
                    "leader advance divides every deposit",
                )
    M = fmpz_mat([[cols[s][i] for s in range(m)] for i in range(len(starts) + 1)])
    H, U = M.hnf(transform=True)
    rk = M.rank()
    K = [
        [int(U[i, j]) for j in range(len(starts) + 1)]
        for i in range(rk, len(starts) + 1)
    ]
    saturation = None
    if rk == m and m >= 32:
        constraint_index = abs(
            int(fmpz_mat([[H[i, j] for j in range(m)] for i in range(m)]).det())
        )
        residual_index = constraint_index
        power = 0
        while residual_index % multiplier == 0:
            residual_index //= multiplier
            power += 1
        Nvars = len(starts) + 1
        KM = fmpz_mat([[g[j] for g in K] for j in range(Nvars)])
        _, KU = KM.hnf(transform=True)
        sat = [[int(KU[i, j]) for j in range(Nvars)] for i in range(len(K), Nvars)]
        need(
            all((sum((a * b for a, b in zip(h, g))) == 0 for h in sat for g in K)),
            "saturated constraints have identical rational kernel",
        )
        SL = fmpz_mat(sat).lll()
        sat_max = max(
            (abs(int(SL[i, j])) for i in range(SL.nrows()) for j in range(SL.ncols()))
        )
        raw_max = max((abs(x) for col in cols[:m] for x in col))
        saturation = dict(
            constraint_index=constraint_index,
            multiplier_power=power,
            remaining_index=residual_index,
            raw_max_bits=math.log2(raw_max),
            saturated_basis_max_bits=math.log2(sat_max),
        )
    weights = [max(1, round((multiplier / 2) ** t)) for t in starts] + [1]
    KL = fmpz_mat([[g[j] * weights[j] for j in range(len(weights))] for g in K]).lll()
    basis = []
    for i in range(KL.nrows()):
        need(
            all((KL[i, j] % weights[j] == 0 for j in range(len(weights)))),
            "weighted lattice stays integral",
        )
        basis.append([int(KL[i, j]) // weights[j] for j in range(len(weights))])
    T = max(starts)
    recs = []
    if seed is None:
        C = Eprefix[length] + multiplier ** odd[length] - 2**length
        need(multiplier == 3 and sign == 1, "formal seed convention")
        seed = -C * pow(multiplier ** odd[length], -1, 2**length) % 2**length
        if not seed:
            seed = 2**length
    xs, zs, replayed = literal(seed, length, multiplier, sign)
    need(replayed == eps[:length], "one positive literal prefix realizer")
    z0 = zs[0]
    for g in basis:
        gam, mu = (g[:-1], g[-1])
        need(
            all(
                (sum((g[i] * cols[s][i] for i in range(len(g)))) == 0 for s in range(m))
            ),
            "aligned zero columns",
        )
        delta = sum((g[i] * cols[m][i] for i in range(len(g))))
        Ns = [
            sum((gam[i] * lam[i][s] * zs[t + s * stride] for i, t in enumerate(starts)))
            + mu
            for s in range(m + 2)
        ]
        for s in range(m + 1):
            defect = sum((g[i] * rawcols[s][i] for i in range(len(g))))
            need(
                Q * Ns[s + 1] == commonP[s] * Ns[s] + defect, "nonstationary transport"
            )
        need(Ns[0].denominator == 1, "same-seed initial value is an ordinary integer")
        initial_value = int(Ns[0])
        need(
            all((v.denominator % 2 for v in Ns)), "future values have odd denominators"
        )
        need(initial_value % Q**m == 0, "full dyadic precision")
        if delta % Q:
            need(
                valuation(initial_value) == m * stride + valuation(delta),
                "nonstationary first-defect valuation",
            )
        if clock == "reference":
            need(stride == 1, "Hankel conversion uses single steps")
            Gamma = [gam[i] * multiplier ** odd[t] for i, t in enumerate(starts)]
            need(
                starts == list(range(len(starts))),
                "consecutive starts for Hankel conversion",
            )
            poly = [0] * (len(Gamma) + 1)
            for i, c in enumerate(Gamma):
                poly[i] -= sign * c
                poly[i + 1] += sign * multiplier * c
            poly[0] -= (multiplier - 1) * mu
            poly[1] += 2 * (multiplier - 1) * mu
            for s in range(m + 1):
                value = sum(
                    (Fraction(c, multiplier ** odd[s + i]) for i, c in enumerate(poly))
                )
                expected = (
                    (multiplier - 1)
                    * sum((g[i] * rawcols[s][i] for i in range(len(g))))
                    / multiplier ** odd[s + 1]
                )
                need(
                    value == expected, "reference clock converts to one Hankel sequence"
                )
        A = sum((c * multiplier ** odd[t] * 2 ** (T - t) for c, t in zip(gam, starts)))
        B = (
            sum((c * Eprefix[t] * 2 ** (T - t) for c, t in zip(gam, starts)))
            + mu * 2**T
        )
        need(A * z0 + B == 2**T * Ns[0], "original seed pullback")
        Wnum = (
            sum((abs(c) * multiplier**t * 2 ** (T - t) for c, t in zip(gam, starts)))
            + abs(mu) * 2**T
        )
        if multiplier == 3 and sign == 1:
            need(abs(A) + abs(B) <= Wnum, "complete positive ternary height bound")
        if not (A or B):
            recs.append(
                dict(g=g, delta=delta, image_zero=True, W_bits=math.log2(Wnum) - T)
            )
            continue
        content = math.gcd(A, B)
        precision = m * stride + T
        if delta % Q:
            precision += valuation(delta)
        primitive = [A // content, B // content]
        original_A, original_B = ((multiplier - 2) * A, sign * A + B)
        original_content = math.gcd(original_A, original_B)
        original = [original_A // original_content, original_B // original_content]
        if multiplier == 3:
            need(
                original_content == content,
                "ternary integer coordinate preserves full content",
            )
        need(
            original_A * seed + original_B == 2**T * Ns[0], "original x seed evaluation"
        )
        recs.append(
            dict(
                g=g,
                delta=delta,
                image_zero=False,
                value_zero=Ns[0] == 0,
                A=A,
                B=B,
                content=content,
                primitive=primitive,
                original_A=original_A,
                original_B=original_B,
                original_content=original_content,
                primitive_original=original,
                W_bits=math.log2(Wnum) - T,
                primitive_surplus=max(0, precision - valuation(content))
                - math.log2(sum(map(abs, primitive))),
                primitive_surplus_original=max(
                    0, precision - valuation(original_content)
                )
                - math.log2(sum(map(abs, original))),
            )
        )
    selected = [r for r in recs if r["delta"] % 2]
    first = min(selected, key=lambda r: r["W_bits"]) if selected else None
    images = [[r["A"], r["B"]] for r in recs if not r["image_zero"]]
    image_rank = fmpz_mat(images).rank() if images else 0
    image_index = None
    if image_rank == 2:
        ih = fmpz_mat(images).hnf()
        image_index = abs(int(ih[0, 0] * ih[1, 1] - ih[0, 1] * ih[1, 0]))
        need(
            image_index % 2 ** (m * stride + T) == 0,
            "image inside ordinary prefix lattice",
        )
    ordinary = fmpz_mat([[1, -seed], [0, 2 ** (m * stride + T)]]).lll()
    ordinary_surplus = []
    for i in range(2):
        aa, bb = (int(ordinary[i, 0]), int(ordinary[i, 1]))
        if aa * seed + bb == 0:
            continue
        cc = math.gcd(aa, bb)
        ordinary_surplus.append(
            max(0, m * stride + T - valuation(cc))
            - math.log2((abs(aa) + abs(bb)) // cc)
        )
    return dict(
        m=m,
        starts=starts,
        stride=stride,
        multiplier=multiplier,
        sign=sign,
        clock=clock,
        seed=seed,
        seed_bits=seed.bit_length(),
        odd=odd,
        omega=omega,
        row_odd_profiles=O,
        saturation=saturation,
        max_lag=max(
            (omega[s] - O[i][s] for i in range(len(starts)) for s in range(m + 2))
        ),
        max_denominator_lag=max(
            (O[i][s] - omega[s] for i in range(len(starts)) for s in range(m + 2))
        ),
        column_clear=clear,
        rank=rk,
        rank_mod2=rank_mod(cols[:m], 2),
        next_rank_mod2=rank_mod(cols, 2),
        image_zero_count=sum((r.get("image_zero", False) for r in recs)),
        value_zero_count=sum((r.get("value_zero", False) for r in recs)),
        image_rank=image_rank,
        image_index=image_index,
        image_index_extra_even=valuation(image_index) - m * stride - T
        if image_index
        else None,
        ordinary_prefix_nonzero_surpluses=ordinary_surplus,
        first_odd=first,
        basis=recs,
    )


def staircase():
    stages = []
    eps, anchors, totals = ([], [], [0])
    for k in (1, 3, 7, 15):
        anchors.append(len(eps))
        s, depths = (0, [])
        for _ in range(k):
            d = (2 * s + 6) // 3
            need(3 * d - 2 * s <= 6, "stage pd inequality")
            depths.append(d)
            eps.extend([1] * d + [0])
            s += d + 1
        stages.append(depths)
        totals.append(len(eps))
    need(
        all((totals[j] > 2 * totals[j - 1] for j in range(1, len(totals)))),
        "superincreasing stage endpoints",
    )
    differences = [
        totals[j] - totals[i] for j in range(1, len(totals)) for i in range(j)
    ]
    need(
        len(differences) == len(set(differences)),
        "distinct designated interval lengths",
    )
    odd, E = prefix_data(eps)
    C = E[-1] + 3 ** odd[-1] - 2 ** len(eps)
    seed = -C * pow(3 ** odd[-1], -1, 2 ** len(eps)) % 2 ** len(eps)
    xs, zs, bits = literal(seed, len(eps))
    need(bits == eps and seed > 0, "finite positive staircase realizer")
    depth_tape = []
    for stage in stages:
        for d in stage:
            depth_tape.extend(list(range(d, 0, -1)) + [0])
    for a in anchors:
        need(depth_tape[a] == 2, "shallow stage anchor")
        need(
            all((3 * depth_tape[t] - 2 * (t - a) <= 6 for t in range(a, len(eps)))),
            "all future formal pd comparisons",
        )
    return dict(
        stages=stages,
        anchors=anchors,
        totals=totals,
        length=len(eps),
        odd_count=odd[-1],
        seed_bits=seed.bit_length(),
        bits=eps,
        seed=seed,
    )


def endpoint_control(eps):
    odd, E = prefix_data(eps)
    T = min(len(eps), 93)
    starts = [0, 3, 11, 27, 41]
    starts = [t for t in starts if t < T]
    rng = random.Random(4359)
    records = []
    for _ in range(5):
        aa = [rng.randint(-7, 7) for t in starts]
        coeff = sum((c * 2 ** (T - t) for c, t in zip(aa, starts)))
        A = sum(
            (
                c * 3 ** (odd[T] - odd[t]) * 3 ** odd[t] * 2 ** (T - t)
                for c, t in zip(aa, starts)
            )
        )
        B = 0
        for c, t in zip(aa, starts):
            local = (E[T] - 3 ** (odd[T] - odd[t]) * E[t]) // 2**t
            B += c * (3 ** (odd[T] - odd[t]) * E[t] * 2 ** (T - t) + local * 2**T)
        need(
            (A, B) == (coeff * 3 ** odd[T], coeff * E[T]),
            "common endpoint is scalar ordinary prefix",
        )
        if coeff:
            content = math.gcd(A, B)
            ordinary_content = math.gcd(3 ** odd[T], E[T])
            need(
                (abs(A) // content, abs(B) // content)
                == (3 ** odd[T] // ordinary_content, abs(E[T]) // ordinary_content),
                "full content leaves ordinary prefix",
            )
        records.append(dict(starts=starts, coefficients=aa, scalar=coeff))
    t = starts[-1]
    coeffs = [1, -(2**t)]
    need(coeffs[0] * 2**T + coeffs[1] * 2 ** (T - t) == 0, "endpoint cancellation")
    return dict(T=T, records=records, cancel_starts=[0, t], cancel_coefficients=coeffs)
