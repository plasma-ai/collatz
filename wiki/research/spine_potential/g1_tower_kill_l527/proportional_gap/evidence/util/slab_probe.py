"""Exact finite source quotient, rational real-bank enclosure and pencil tests."""

from __future__ import annotations

import json
import math

from flint import fmpq, fmpq_mat, fmpz_mat

from util.asymmetric_windows import expected, require, vp_int
from util.covolume_dual import build, logq, reduce_gram


def real_bank(a, count):
    # Positive magnitudes. The proof in L3682 gives ratio <3/5 at a>=3.
    partial = fmpq(0)
    S = G = 0
    for i in range(count + 1):
        depth = 10 + i
        gap = (3 * (11 + i) + 9) // 10
        S += depth
        term = fmpq(((1 << gap) - 1) << (G + S - 10), a**S)
        if i < count:
            partial += term
        else:
            remainder = term * fmpq(5, 2)
        G += gap
    return -partial, remainder


def emit(**kw):
    print(json.dumps(kw), flush=True)


def run(h, a):
    d = build(h, a)
    U, QR, ll = reduce_gram(d['Q'], passes=20)
    source = fmpq_mat(d['R']) * d['L']
    proj = [(0, 1), (3, 1), (8, 2), (11, 2), (15, 2), (16, 2)]
    out = []
    for i in range(55):
        A, B0, B1 = [
            sum((w * source[i, 20 * s + e] for e, w in proj), fmpq(0)) for s in range(3)
        ]
        C = B0 / a**10 + (A - B1) / 1024
        require(A.q == C.q == 1, 'both projected output coefficients integral')
        out.append([int(A), int(C)])
    O = fmpz_mat(out)
    OR = U * O
    OH, OT = O.hnf(transform=True)
    require(OT * O == OH and abs(OT.det()) == 1, 'exact output HNF')
    image = fmpz_mat([[OH[i, j] for j in range(2)] for i in range(2)])
    require(image.det() != 0, 'rank-two actual output image')
    gA = math.gcd(*(row[0] for row in out))
    L = d['m'] - 2 * h
    K0 = L * (L + 21) // 2 + 10
    require(gA % a**K0 == 0, 'forced multiplier content of projected A')
    k = d['m'] + h + 1
    raw = 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200
    V = min(
        (raw + 20 * ((expected(h, d['m'], delta)[4] + 19) // 20)) // 20
        for delta in range(-d['D'], d['D'] + 2)
    )
    from util.core import bank

    rho2 = bank(a, 1, 10, V + 8)
    # core.bank takes the dyadic bit count; all input images obey the same bank.
    require(
        all((row[0] * rho2 - row[1]) % (1 << V) == 0 for row in out),
        'common fixed-bank precision',
    )
    center, error = real_bank(a, 8 * h + 100)
    rows = []
    for i in range(55):
        c1, c0 = int(OR[i, 0]), int(OR[i, 1])
        err = abs(c1 * center - c0) + abs(c1) * error
        height = abs(c1) + abs(c0)
        rows.append(
            dict(
                row=i,
                norm=ll[i],
                logA=logq(fmpq(abs(c1))),
                logerror=logq(err),
                escape=bool(c1 and abs(c1) > 2 * err),
                escape_minus=bool(c1 and abs(c1) > 2 * err),
                ratio=logq(fmpq(abs(c1))) - min(d['X']) - ll[i] if c1 else None,
                margin=V - height.bit_length() if height else None,
                zero=not height,
            )
        )
    # Canonical rank-two lattice of integral covectors in the output pencil.
    PC = fmpq_mat(O) * fmpq_mat(image).inv()
    require(all(x.q == 1 for x in PC.entries()), 'saturated integral pencil basis')
    QI = d['Q'].inv()
    GP = PC.transpose() * QI * PC
    UP, GPR, pl = reduce_gram(GP, passes=20)
    PA = fmpq_mat([[O[i, 0]] for i in range(55)])
    anorm = (PA.transpose() * QI * PA)[0, 0]
    EC = fmpq_mat([[center * O[i, 0] - O[i, 1]] for i in range(55)])
    enorm2 = (EC.transpose() * QI * EC)[0, 0]
    # Triangle bound squared, paying the rational interval uncertainty.
    ebound2 = 2 * enorm2 + 2 * error**2 * anorm
    require(ebound2 > 0, 'positive rational bound for the remainder dual norm')
    for i in range(55):
        rows[i]['uniform_escape'] = bool(int(OR[i, 0]) ** 2 > 4 * QR[i, i] * ebound2)
    PV = PC * fmpq_mat(UP.transpose())
    pencil = []
    for i in range(2):
        v = fmpq_mat([[PV[j, i]] for j in range(55)])
        cross = (v.transpose() * QI * PA)[0, 0]
        norm = (v.transpose() * QI * v)[0, 0]
        perp = norm - cross**2 / anorm
        require(perp >= 0, 'nonnegative exact angular distance')
        pencil.append(
            dict(norm=pl[i], log_sine=logq(perp / norm) / 2 if perp else None)
        )
    # The exact rank53 zero-output kernel; no projection is used as a lift.
    K = fmpz_mat([[OT[i, j] for j in range(55)] for i in range(2, 55)])
    require(fmpz_mat(53, 2) == K * O, 'exact zero-output kernel')
    # Reduction is diagnostic only; precondition in the already short Q basis.
    Kr = fmpq_mat(K) * fmpq_mat(U).inv()
    require(all(x.q == 1 for x in Kr.entries()), 'integral kernel basis change')
    KP = fmpz_mat([[int(Kr[i, j]) for j in range(55)] for i in range(53)]).lll()
    GK = fmpq_mat(KP) * QR * fmpq_mat(KP.transpose())
    UK, GKR, kl = reduce_gram(GK, passes=12)
    GKI = GKR.inv()
    kernel_lower = logq(1 / max(GKI[i, i] for i in range(53))) / 2
    # First test in the full dual; testing a projection alone cannot certify
    # either membership in the saturated pencil or the norm of a lift.
    UD, QDR, dl = reduce_gram(QI, passes=20)
    angles = []
    tau = fmpq(8597, 900)
    cone_rate = (math.log2(a) - 1.3) * float(tau)
    for i in range(55):
        v = fmpq_mat([[UD[i, j] for j in range(55)]])
        cross = (v * QI * PA)[0, 0]
        perp = QDR[i, i] - cross**2 / anorm
        require(perp >= 0, 'exact full-dual angular distance')
        angles.append(logq(perp / QDR[i, i]) / 2 if perp else -math.inf)
    detout = abs(int(image.det()))
    require(detout % (1 << V) == 0, 'output image lies in the precision lattice')
    summary = dict(
        h=h,
        a=a,
        Xmin=min(d['X']),
        V=V,
        logcovQ=logq(d['Q'].det()) / 2,
        norm_range=[min(ll), max(ll)],
        count_nonzero=sum(not r['zero'] for r in rows),
        escape_count=sum(r['escape'] for r in rows),
        uniform_escape_count=sum(r['uniform_escape'] for r in rows),
        log_remainder_dual_upper=logq(ebound2) / 2,
        log_A_dual_norm=logq(anorm) / 2,
        ratio_range=[
            min(r['ratio'] for r in rows if r['ratio'] is not None),
            max(r['ratio'] for r in rows if r['ratio'] is not None),
        ],
        margin_range=[
            min(r['margin'] for r in rows if r['margin'] is not None),
            max(r['margin'] for r in rows if r['margin'] is not None),
        ],
        gA_log=logq(fmpq(gA)),
        v_a_gA=vp_int(gA, a),
        K0=K0,
        log_output_index=logq(fmpq(detout)) - V,
        logcov_kernel=logq(GK.det()) / 2,
        kernel_norm_range=[min(kl), max(kl)],
        kernel_log_lower=kernel_lower,
        full_dual_norm_range=[min(dl), max(dl)],
        full_dual_log_sine_range=[min(angles), max(angles)],
        full_dual_basis_in_cone=sum(x < -cone_rate * h * h for x in angles),
        pencil=pencil,
        real_bank=float(center),
        real_bank_error_log=logq(error),
    )
    prim = []
    local = []
    for i in range(55):
        c1, c0 = int(OR[i, 0]), int(OR[i, 1])
        content = math.gcd(c1, c0)
        va, vb = vp_int(c1, a), vp_int(c0, a)
        local.append([i, va, vb, va > vb])
        if content:
            rows[i]['common_content'] = str(content)
            rows[i]['primitive_margin'] = (
                V - vp_int(content, 2) - ((abs(c1) + abs(c0)) // content).bit_length()
            )
            prim.append(rows[i]['primitive_margin'])
    summary.update(
        primitive_margin_range=[min(prim), max(prim)],
        output_global_content=str(math.gcd(*(int(x) for x in image.entries()))),
        vertical_step_over_2V=str(int(image[1, 1]) // (1 << V)),
        a_adic_escape_count=sum(r[3] for r in local),
    )
    emit(stage='slab_result', **summary)
    return dict(
        summary=summary,
        rows=rows,
        a_adic_escape=local,
        output_basis=[[str(OR[i, j]) for j in range(2)] for i in range(55)],
        output_image=[[str(image[i, j]) for j in range(2)] for i in range(2)],
    )
