import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)
from .series import series, sparse_control

OUTPUT = Path(__file__).resolve().parents[1] / 'output'

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def ev(p, t):
    s = F(0)
    for c in reversed(p):
        s = s * t + c
    return s


def primitive(row):
    row = {i: a for i, a in row.items() if a}
    if not row:
        return row
    content = math.gcd(*row.values())
    if row[max(row)] < 0:
        content = -content
    return {i: a // content for i, a in row.items()}


def subtract(a, row, b, old):
    out = {i: a * v for i, v in row.items()}
    for i, v in old.items():
        out[i] = out.get(i, 0) - b * v
    return primitive(out)


def v2(a):
    a = F(a)
    check(a, 'a')
    return (
        (abs(a.numerator) & -abs(a.numerator)).bit_length()
        - 1
        - (a.denominator & -a.denominator).bit_length()
        + 1
    )


def run(kind, D, J):
    L = 9 * D // 5 + 1
    cs = sparse_control(L + D) if kind == 'ctl' else series(kind, L + D)
    rows = []
    pivots = {}
    debt = []
    maximum = 0
    for n in range(D + 1, L):
        row = primitive(
            {j: cs[n - j] for j in range(D + 1) if not 1 <= j <= J and cs[n - j]}
        )
        while row and max(row) in pivots:
            p = max(row)
            row = subtract(pivots[p][p], row, row[p], pivots[p])
        if row:
            p = max(row)
            pivots[p] = row
            maximum = max(maximum, max((abs(a).bit_length() for a in row.values())))
            if abs(row[p]) != 1:
                debt.append(
                    dict(
                        n=n,
                        pivot=p,
                        coefficient=str(row[p]),
                        row={str(k): str(v) for k, v in sorted(row.items())},
                    )
                )
    qs = [F(0)] * (D + 1)
    qs[0] = 1
    compatible = 0 not in pivots
    if compatible:
        for p, row in sorted(pivots.items()):
            qs[p] = -sum((F(a) * qs[j] for j, a in row.items() if j != p)) / row[p]
        check(
            all(
                (
                    sum((qs[j] * cs[n - j] for j in range(D + 1))) == 0
                    for n in range(D + 1, L)
                )
            ),
            'all((sum((qs[j] * cs[n - j] for j in range(D + 1))) == 0 for n in range(D + 1, L)))',
        )
        ps = [sum((qs[j] * cs[n - j] for j in range(n + 1))) for n in range(D + 1)]
        den = math.lcm(*(a.denominator for a in ps + qs))
        height = max((abs(a * den) for a in ps + qs))
        tau = sum((abs(q) * F(2, 3) ** j for j, q in enumerate(qs) if j), F(0))
        px, qx = (ev(ps, F(2, 3)), ev(qs, F(2, 3)))
        vd = math.lcm(px.denominator, qx.denominator)
        aa, bb = (int(vd * px), int(vd * qx))
        content = math.gcd(aa, bb)
        aa, bb = (aa // content, bb // content)
        scale = F(vd, content)
        support = [(j, c) for j, c in enumerate(cs) if c]
        raw_e = min(
            (
                v2(q) + i + next((j + v2(c) for j, c in support if j + i >= L))
                for i, q in enumerate(qs)
                if q
            )
        )
        e = raw_e + v2(scale)
        hh = abs(aa) + 243 * abs(bb)
        prec = max(1, e) + 64
        mod = 2**prec
        fmod = (
            sum((c * pow(2, j, mod) * pow(3, -j, mod) for j, c in support if j < prec))
            % mod
        )
        if prec >= len(cs):
            extra = sparse_control(prec) if kind == 'ctl' else series(kind, prec)
            fmod = (
                sum(
                    (
                        c * pow(2, j, mod) * pow(3, -j, mod)
                        for j, c in enumerate(extra)
                        if j < prec and c
                    )
                )
                % mod
            )
        er = (aa - bb * fmod) % mod
        check(not er or v2(er) >= e, 'not er or v2(er) >= e')
        check(er, "'Increase precision before reporting an exact valuation'")
        exact_e = v2(er)
        eval_data = dict(
            den_v2=v2(den),
            den_odd_bits=(den // 2 ** v2(den)).bit_length(),
            raw_e=raw_e,
            scale_v2=v2(scale),
            eval_e=e,
            eval_height_bits=hh.bit_length(),
            eval_margin=e - math.log2(hh),
            exact_e=exact_e,
            exact_margin=exact_e - math.log2(hh),
            evaluated_primitive=[str(aa), str(bb)],
            P=[[str(a.numerator), str(a.denominator)] for a in ps],
            Q=[[str(a.numerator), str(a.denominator)] for a in qs],
        )
    else:
        den, height, tau = (0, F(0), F(0))
        eval_data = {}
    path = OUTPUT / f'elimination_{kind}_{D}_{J}.json'
    path.write_text(
        json.dumps(
            dict(
                kind=kind,
                D=D,
                L=L,
                J=J,
                pivots={
                    str(p): {str(k): str(v) for k, v in row.items()}
                    for p, row in pivots.items()
                },
                debt=debt,
                evaluation=eval_data,
            )
        )
    )
    first = debt[0] if debt else None
    return dict(
        kind=kind,
        D=D,
        J=J,
        rank=len(pivots),
        nonunit=len(debt),
        max_pivot_bits=maximum,
        first_nonunit=None
        if first is None
        else {k: v for k, v in first.items() if k != 'row'},
        q0_free=compatible,
        particular_den_bits=den.bit_length(),
        particular_height_bits=int(height).bit_length(),
        tau_float=float(tau) if tau < 10**300 else 'large',
        **{
            k: v
            for k, v in eval_data.items()
            if k not in ('P', 'Q', 'evaluated_primitive')
        },
    )
