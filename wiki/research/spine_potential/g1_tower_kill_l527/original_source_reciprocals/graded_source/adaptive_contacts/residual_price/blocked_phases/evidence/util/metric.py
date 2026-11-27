"""Exact auxiliary repair tests; guards remain active under Python -O."""

from fractions import Fraction as Q
from math import log2
from flint import fmpq_mat
from .exact import Module, source, hnf_rows, split, ev, odd_sat
from .lattice import selected, lift_of, lll, babai, fiber_price


def logq(q):
    q = Q(q)
    return None if not q else log2(abs(q.numerator)) - log2(q.denominator)


def gs(B):
    V = []
    for b in B:
        t = list(map(Q, b))
        for u in V:
            a = sum((Q(x) * y for x, y in zip(b, u))) / sum((y * y for y in u))
            t = [x - a * y for x, y in zip(t, u)]
        V.append(t)
    return V


def inc(low, big, v):
    out = [0] * len(big.cols)
    pos = {c: i for i, c in enumerate(big.cols)}
    for x, (j, h) in zip(v, low.cols):
        out[pos[j, h]] -= 2 * x
        out[pos[j, h + 1]] += 2 * x
    return out


def metric_case(label, x, p, caps, N):
    C = (p - 2) * x + 1
    c = source(x, N + 2, p)
    big = Module('F', c, p, len(caps) - 1, caps, C)
    low = Module('F', c, p, len(caps) - 1, [b - 1 for b in caps], C)
    K = big.kernel_at(N)
    B, lifts, Z = split(big, K)
    if not B or not any((ev(J, C) for J in B)):
        return dict(label=label, N=N, captured=True)
    J = selected(big, odd_sat(B), C)[1]
    den, v = lift_of(J, B, lifts)
    if not den % 2:
        raise ArithmeticError('Exact obligation failed: den % 2')
    J = [den * a for a in J]
    w = big.weights()
    vw = [a * b for a, b in zip(v, w)]
    Kl = low.kernel_at(N)
    wl = [2**h * p ** (big.D - h) * abs(C) ** j for j, h in low.cols]
    L = lll([[a * b for a, b in zip(t, wl)] for t in Kl])
    AL = [inc(low, big, t) for t in L]
    if not hnf_rows(AL) == hnf_rows([[a * b for a, b in zip(t, w)] for t in Z]):
        raise ArithmeticError(
            'Exact obligation failed: hnf_rows(AL) == hnf_rows([[a * b for a, b in zip(t, w)] for t in Z])'
        )
    out = dict(
        label=label,
        N=N,
        caps=caps,
        selected_J=J,
        odd_clearing=den,
        value=ev(J, C),
        rank_fiber=len(Z),
        price=fiber_price(big, v, Z),
    )
    if not L:
        return out
    G = fmpq_mat(AL) * fmpq_mat(AL).transpose()
    BV = fmpq_mat([[sum((a * b for a, b in zip(t, vw))) for t in AL]])
    co = BV * G.inv()
    coeff = [
        Q(int(co[0, i].numerator), int(co[0, i].denominator)) for i in range(len(L))
    ]
    beta = [
        sum((coeff[i] * L[i][j] for i in range(len(L)))) for j in range(len(low.cols))
    ]
    par = inc(low, big, beta)
    perp = [Q(a) - b for a, b in zip(vw, par)]
    if not all((sum((a * b for a, b in zip(t, perp))) == 0 for t in AL)):
        raise ArithmeticError(
            'Exact obligation failed: all((sum((a * b for a, b in zip(t, perp))) == 0 for t in AL))'
        )
    near = babai(beta, L)
    diff = [a - b for a, b in zip(beta, near)]
    candidate = [a - b for a, b in zip(vw, inc(low, big, diff))]
    if not all((t.denominator == 1 for t in candidate)):
        raise ArithmeticError(
            'Exact obligation failed: all((t.denominator == 1 for t in candidate))'
        )
    if not sum((x * x for x in candidate)) == sum((x * x for x in perp)) + sum(
        (x * x for x in inc(low, big, near))
    ):
        raise ArithmeticError(
            'Exact obligation failed: sum((x * x for x in candidate)) == sum((x * x for x in perp)) + sum((x * x for x in inc(low, big, near)))'
        )
    rho2 = sum((sum((x * x for x in t)) for t in gs(L))) / 4
    Hinv = (fmpq_mat(L) * fmpq_mat(L).transpose()).inv()
    shortest_dual2 = min(
        (
            Q(int(Hinv[i, i].numerator), int(Hinv[i, i].denominator))
            for i in range(len(L))
        )
    )
    rho_lower2 = 1 / (4 * shortest_dual2)
    perp2 = sum((x * x for x in perp))
    cand2 = sum((x * x for x in candidate))
    near2 = sum((x * x for x in near))
    if not (near2 <= rho2 and cand2 <= perp2 + 16 * rho2):
        raise ArithmeticError(
            'Exact obligation failed: near2 <= rho2 and cand2 <= perp2 + 16 * rho2'
        )
    out.update(
        point_squared=[near2.numerator, near2.denominator],
        radius_lower_squared=[rho_lower2.numerator, rho_lower2.denominator],
        radius_upper_squared=[rho2.numerator, rho2.denominator],
        lower_cap_babai_l2_log=logq(near2) / 2 if near2 else None,
        lower_cap_radius_upper_l2_log=logq(rho2) / 2,
        lower_cap_radius_lower_l2_log=logq(rho_lower2) / 2,
        point_upper_to_radius_lower_log=logq(near2 / rho_lower2) / 2 if near2 else None,
        projected_point_to_radius_ratio_log=logq(near2 / rho2) / 2 if near2 else None,
        repaired_bound_l2_log=logq(perp2 + 16 * rho2) / 2,
        constructed_l2_log=logq(cand2) / 2,
        constructed_l1_log=logq(sum((abs(x) for x in candidate))),
        perp_l2_log=logq(perp2) / 2 if perp2 else None,
    )
    return out
