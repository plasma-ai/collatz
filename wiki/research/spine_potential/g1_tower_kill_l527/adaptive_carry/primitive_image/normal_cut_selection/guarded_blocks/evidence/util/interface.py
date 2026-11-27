"""Separate primitive-character and source-frontier minima."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
from math import gcd, log2
import json

HERE = OUT
from bootstrap import cs, integral
from guarded_transport import v2
from flint import fmpz_mat


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))


def norm1(v):
    return sum((abs(x) for x in v))


def run(kind, n):
    N = 2 * n
    M = 27 if kind == "seed27" else None
    f = (
        cs.orbit_coefficients(M, N + 1)
        if M is not None
        else cs.coefficients(cs.forms.depths("tm", 1000), N + 1)
    )
    rows = cs.module(f, N)
    _require(
        all((cs.degree(r) == n for r in rows)), "all((cs.degree(r) == n for r in rows))"
    )
    B = integral.saturated(
        *(tuple((int(row[0][i]) for i in range(n + 1))) for row in rows)
    )
    weight = [2**i * 3 ** (n - i) for i in range(n + 1)]
    Jy = []
    Jx = []
    Cs = []
    for P in B:
        C = [
            sum((P[i] * f.get(j - i, 0) for i in range(min(j, n) + 1)))
            for j in range(n + 1)
        ]
        _require(
            all(
                (
                    sum((P[i] * f.get(j - i, 0) for i in range(n + 1))) == 0
                    for j in range(n + 1, N)
                )
            ),
            "all((sum((P[i] * f.get(j - i, 0) for i in range(n + 1))) == 0 for j in range(n + 1, N)))",
        )
        u = dot(P, weight)
        v = dot(C, weight)
        Jy.append((u, v))
        Jx.append((u, u + v))
        Cs.append(C)
        _require(gcd(u, v) == gcd(u, u + v), "gcd(u, v) == gcd(u, u + v)")
    det = cs.combine.det(*Jy)
    _require(
        det == cs.combine.det(*Jx) and det % (1 << 2 * n) == 0,
        "det == cs.combine.det(*Jx) and det % (1 << 2 * n) == 0",
    )
    PP = [cs.Poly(list(P)) for P in B]
    CC = [cs.Poly(C) for C in Cs]
    contact = PP[0] * CC[1] - PP[1] * CC[0]
    _require(
        contact.degree() == 2 * n and all((contact[j] == 0 for j in range(2 * n))),
        "contact.degree() == 2 * n and all((contact[j] == 0 for j in range(2 * n)))",
    )
    _require(
        int(contact[2 * n]) == det // (1 << 2 * n),
        "int(contact[2 * n]) == det // (1 << 2 * n)",
    )
    Ty = [
        (
            weight[i] * (Jy[1][1] * B[0][i] - Jy[0][1] * B[1][i]),
            weight[i] * (-Jy[1][0] * B[0][i] + Jy[0][0] * B[1][i]),
        )
        for i in range(n + 1)
    ]
    Tx = [(a - b, b) for a, b in Ty]
    for y in Jy:
        _require(
            cs.apply(Tx, (y[0], sum(y))) == cs.apply(Ty, y),
            "cs.apply(Tx, (y[0], sum(y))) == cs.apply(Ty, y)",
        )
    Gram = [
        [
            dot(
                [B[i][k] * weight[k] for k in range(n + 1)],
                [B[j][k] * weight[k] for k in range(n + 1)],
            )
            for j in range(2)
        ]
        for i in range(2)
    ]
    Qy = [
        [F(sum((row[i] * row[j] for row in Ty)), det * det) for j in range(2)]
        for i in range(2)
    ]
    Qx = [
        [F(sum((row[i] * row[j] for row in Tx)), det * det) for j in range(2)]
        for i in range(2)
    ]
    _require(
        Qx[0][0] == Qy[0][0] - 2 * Qy[0][1] + Qy[1][1],
        "Qx[0][0] == Qy[0][0] - 2 * Qy[0][1] + Qy[1][1]",
    )
    _require(
        Qx[0][1] == Qy[0][1] - Qy[1][1] and Qx[1][1] == Qy[1][1],
        "Qx[0][1] == Qy[0][1] - Qy[1][1] and Qx[1][1] == Qy[1][1]",
    )
    two = 1 << v2(det)
    hh = fmpz_mat([list(r) for r in Jy] + [[two, 0], [0, two]]).hnf()
    L = [
        (int(hh[i, 0]), int(hh[i, 1]))
        for i in range(hh.nrows())
        if hh[i, 0] or hh[i, 1]
    ]
    _require(
        len(L) == 2 and abs(cs.combine.det(*L)) == two,
        "len(L) == 2 and abs(cs.combine.det(*L)) == two",
    )
    if L[0][0] % 3 == 0:
        L.reverse()
    _require(L[0][0] % 3, "L[0][0] % 3")
    factor = L[1][0] * pow(L[0][0], -1, 3) % 3
    guard_basis = [cs.scale(L[0], 3), cs.add(L[1], L[0], -factor)]
    z1, z2 = guard_basis
    vv1, vv2 = (cs.apply(Ty, z1), cs.apply(Ty, z2))
    for _ in range(10000):
        if dot(vv2, vv2) < dot(vv1, vv1):
            z1, z2, vv1, vv2 = (z2, z1, vv2, vv1)
        k = cs.combine.near(dot(vv1, vv2), dot(vv1, vv1))
        if not k:
            break
        z2 = cs.add(z2, z1, -k)
        vv2 = cs.add(vv2, vv1, -k)
    else:
        raise AssertionError("Gauss limit")
    chosen, vv = (z1, vv1) if z1[1] % 3 else (z2, vv2)
    _require(
        chosen[0] % 3 == 0 and chosen[1] % 3, "chosen[0] % 3 == 0 and chosen[1] % 3"
    )
    g = gcd(*chosen)
    _require(g > 0 and g & g - 1 == 0, "g > 0 and g & g - 1 == 0")
    alpha = F(cs.combine.det(chosen, Jy[1]), det)
    beta = F(cs.combine.det(Jy[0], chosen), det)
    pre = [alpha * B[0][i] + beta * B[1][i] for i in range(n + 1)]
    _require(
        all((p.denominator & 1 for p in pre)), "all((p.denominator & 1 for p in pre))"
    )
    oddcost = F(norm1(vv), abs(det))
    fullcost = oddcost / g
    x = (chosen[0] // g, sum(chosen) // g)
    _require(
        x[0] % 3 == 0 and x[1] % 3 and (gcd(*x) == 1),
        "x[0] % 3 == 0 and x[1] % 3 and (gcd(*x) == 1)",
    )
    H = N + (1 + sum(f.values())).bit_length()
    prec = 4 * N + 512
    src = (
        M
        if M is not None
        else cs.verify_forms.original_seed(cs.forms.depths("tm", 1000), prec)
    )
    value = (x[0] * src + x[1]) % (1 << prec)
    _require(value, "value")
    rawvalue = (chosen[0] * src + sum(chosen)) % (1 << prec)
    _require(
        rawvalue and v2(rawvalue) - v2(g) == v2(value),
        "rawvalue and v2(rawvalue) - v2(g) == v2(value)",
    )
    _require(
        F(2) ** v2(rawvalue) / oddcost == F(2) ** v2(value) / fullcost,
        "F(2) ** v2(rawvalue) / oddcost == F(2) ** v2(value) / fullcost",
    )
    rho = src % (1 << H)
    Tfront = [(a - rho * b, (1 << H) * b) for a, b in Tx]
    root = (1, (rho - M) // (1 << H)) if M is not None else None
    (first, zfirst), _ = integral.minimum(Tfront, odd_first=True)
    (guarded, zguard), _ = integral.minimum(Tfront, excluded=root, odd_first=True)
    firstx = (zfirst[0], (1 << H) * zfirst[1] - rho * zfirst[0])
    guardedx = (zguard[0], (1 << H) * zguard[1] - rho * zguard[0])

    def bits(x):
        return log2(abs(x.numerator)) - log2(x.denominator)

    result = dict(
        kind=kind,
        n=n,
        N=N,
        H=H,
        raw_B_hex=[[hex(x) for x in row] for row in B],
        raw_C_hex=[[hex(x) for x in row] for row in Cs],
        Jy_hex=[[hex(x) for x in row] for row in Jy],
        Jx_hex=[[hex(x) for x in row] for row in Jx],
        weighted_Gram_hex=[[hex(x) for x in row] for row in Gram],
        Qy=[[str(x) for x in row] for row in Qy],
        Qx=[[str(x) for x in row] for row in Qx],
        primitive_guard=dict(
            first_y_pair_hex=[hex(x) for x in z1],
            first_is_actual_root=M is not None and z1[0] * (M + 1) + z1[1] == 0,
            chosen_y_pair_hex=[hex(x) for x in chosen],
            full_x_pair_hex=[hex(x) for x in x],
            raw_gcd_two=v2(g),
            primitive_value_v2=v2(value),
            primitive_slope_odd=bool(x[0] & 1),
            log2_normalized_mu=bits(F(dot(vv, vv), det * det)) / 2 - n * log2(3),
            contact_gain_bits=2 * n - bits(oddcost),
            exact_gain_bits=v2(value) - bits(fullcost),
        ),
        source_frontier=dict(
            first_x_pair_hex=[hex(x) for x in firstx],
            first_is_actual_root=M is not None and firstx[0] * M + firstx[1] == 0,
            guarded_x_pair_hex=[hex(x) for x in guardedx],
            guard_gain_bits=H + log2(abs(det)) - log2(guarded),
            primitive_three_guard=guardedx[0] % 3 == 0 and guardedx[1] % 3 != 0,
        ),
    )
    (OUT / f"interface_{kind}_{n}.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        {
            k: v
            for k, v in result.items()
            if k
            not in (
                "raw_B_hex",
                "raw_C_hex",
                "Jy_hex",
                "Jx_hex",
                "weighted_Gram_hex",
                "Qy",
                "Qx",
            )
        },
        flush=True,
    )
