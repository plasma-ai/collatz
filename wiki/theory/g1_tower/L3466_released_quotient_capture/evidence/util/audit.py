from tools import Checker

CHECKER = Checker(quiet=True)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


"""Exact source normalization, image and threshold checks; no asymptotic inference from tables."""
import importlib.util
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)
sys.set_int_max_str_digits(0)
spec = importlib.util.spec_from_file_location(
    'source_quotient',
    ROOT
    / 'wiki/theory/g1_tower/L3461_projective_source_quotient/evidence/util/quotient.py',
)
qm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qm)
ex = qm.ex


def enc(z):
    if isinstance(z, F):
        return [z.numerator, z.denominator]
    raise TypeError(type(z))


def lg(z):
    z = F(z)
    return math.log2(z.numerator) - math.log2(z.denominator)


def odd_source(M, N):
    x = M
    ev = 0
    phi = []
    xs = []
    es = []
    while len(phi) < N:
        if x % 2:
            phi.append(2**ev)
            xs.append(x)
            es.append(ev)
            x = (3 * x + 1) // 2
        else:
            ev += 1
            x //= 2
    return (phi, xs, es)


def reset_source(x, N):
    d = ex.v2(x + 1)
    ds = [d]
    gs = []
    support = 0
    while support <= N:
        x = 3**d * ((x + 1) // 2**d) - 1
        g = ex.v2(x)
        x //= 2**g
        d = ex.v2(x + 1)
        ds.append(d)
        gs.append(g)
        support += d
    return (ex.prefix_series(ds, gs, N), ds, gs)


def stats(q, label, f=None, M=None):
    det = abs(ex.determinant(*q.image))
    e = q.common_precision
    idx = F(det, 2**e)
    hd = qm.frac(q.metric_matrix.det())
    theta2 = F(2 ** (4 * (e + q.clock)), det**2) / hd
    modulus = 2**e
    residue = (
        sum(
            (
                z * pow(2, j, modulus) * pow(q.xden, -j, modulus)
                for j, z in enumerate(q.phi)
            )
        )
        % modulus
    )
    u, v = ex.gauss(q.image, q.metric)
    ug, vg = ex.gauss([[modulus, 0], [residue, 1]], q.metric)
    res = dict(
        label=label,
        D=q.D,
        L=q.L,
        e=e,
        idx=idx,
        detH=hd,
        theta2=theta2,
        theta_log2=lg(theta2) / 2,
        theta_degree_log2=lg(theta2) / 2 - math.log2(2 * q.D + 2),
        image=q.image,
        shortest=u,
        second=v,
        gamma_shortest=ug,
        shortest_square=q.metric(u, u),
        gamma_shortest_square=q.metric(ug, ug),
    )
    if f is not None:
        fd = F(f)
        bank = [fd.numerator, fd.denominator]
        coords = [
            F(ex.determinant(bank, q.image[1]), det),
            F(ex.determinant(q.image[0], bank), det),
        ]
        mu = math.lcm(*(z.denominator for z in coords))
        cap = F(u[0]) == fd * u[1]
        capg = F(ug[0]) == fd * ug[1]
        res.update(
            f=f,
            M=M,
            mu0=mu,
            bank_square=q.metric(bank, bank),
            captured=cap,
            gamma_captured=capg,
        )
        if M is not None:
            res['threshold_ratio_square'] = theta2 / F(
                F(4, 3) * (2 * q.D + 2) ** 2 * M**4
            )
            ck(
                cap or res['threshold_ratio_square'] <= 1,
                "cap or res['threshold_ratio_square'] <= 1",
            )
    print(
        label,
        'D,L',
        q.D,
        q.L,
        'e',
        e,
        'idx',
        str(idx)[:30],
        'logTheta',
        round(res['theta_log2'], 4),
        'logTheta/m',
        round(res['theta_degree_log2'], 4),
        'captured',
        res.get('captured'),
        'gamma',
        res.get('gamma_captured'),
        flush=True,
    )
    return res


def basic():
    out = []
    for M in [1, 7, 27, 703, 2**20 - 1]:
        raw, xs, es = odd_source(M, 160)
        phi, ds, gs = reset_source(M, 120)
        d = ds[0]
        bank = (M + 1) // 2**d
        for j in range(120):
            left = raw[j] - (raw[j - 1] if j else 0)
            right = (1 if j == 0 else 0) + (phi[j - d] if j >= d else 0)
            ck(left == right, 'left == right')
        for D, L in [
            (4, 5),
            (6, 7),
            (8, 9),
            (12, 13),
            (16, 17),
            (20, 21),
            (8, 13),
            (12, 19),
            (20, 31),
        ]:
            for kind, cs, ff, beta, mm in [
                ('raw', raw, -3 * M, 3, M),
                ('reset', phi, -(3**d) * bank, 3**d, bank),
            ]:
                try:
                    q = qm.Quotient(cs, D, L, 1, beta, 3, (1, 0, beta))
                except ArithmeticError as exc:
                    if str(exc) != 'full rational evaluation rank':
                        raise
                    out.append(dict(label=f'{kind}_{M}', D=D, L=L, rank_collapse=True))
                    continue
                out.append(stats(q, f'{kind}_{M}', ff, mm))
    return out


def retained():
    asset = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']
    ds, gs = (asset['depths'], asset['gaps'])
    j = ds.index(33)
    S = T = E = 0
    for i in range(j):
        E = 3 ** ds[i] * E + (2 ** gs[i] - 1) * 2**T
        S += ds[i]
        T += gs[i] + ds[i + 1]
    d = ds[j]
    a = 2**T
    b = 3**d * (E + 3**S)
    phi = ex.prefix_series(ds[j:], gs[j:], sum(ds[j + 1 :]) - 1)
    ff = -(3**d) * ((3**S * asset['M'] + E) // 2**T)
    out = []
    for L in [86, 106, 118, 153]:
        q = qm.Quotient(phi, 80, L, a, b, 3, (a, 3**d * E, 3 ** (S + d)), T)
        out.append(stats(q, 'moved', ff, asset['M']))
    for D, L in [(40, 73), (60, 113), (80, 145), (80, 153), (96, 184)]:
        for kind in ['binary', 'burst']:
            phi = ex.binary(400) if kind == 'binary' else ex.burst(400)
            q = qm.Quotient(phi, D, L)
            out.append(
                stats(
                    q,
                    kind,
                    -27 * asset['M'] if kind == 'burst' else None,
                    asset['M'] if kind == 'burst' else None,
                )
            )
    return out


def original():
    asset = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']
    phi = ex.burst(400)
    out = []
    for L in [153, 173, 185, 220]:
        q = qm.Quotient(phi, 147, L)
        out.append(stats(q, 'original', -27 * asset['M'], asset['M']))
    return out


def threshold():
    out = []
    for M in [27, 703, 2**20 - 1]:
        raw, xs, es = odd_source(M, 120)
        s = 1
        while s < 50:
            if es[s] == es[s - 1]:
                s += 1
                continue
            D = 1
            while s + D < len(es) and es[s + D] == es[s]:
                D += 1
            if D > 8:
                s += D
                continue
            L = s + D
            if L > D and L <= 2 * D:
                rows = ex.kernel(raw, D, L)
                vals = [ex.evaluate(r, D) for r in rows]
                f = -3 * M
                c = raw[s]
                for row, (A, B) in zip(rows, vals):
                    q1 = sum(row[D + 1 :])
                    rhs = F((xs[s] + 1) * B, 2**D) - F(3, 2) ** (s - 1) * F(
                        A - f * B, c * 2 ** (D + 1)
                    )
                    ck(q1 == rhs, 'q1 == rhs')
                if len(vals) >= 2 and qm.matrix(vals).rank() == 2:
                    q = qm.Quotient(raw, D, L, 1, 3, 3, (1, 0, 3))
                    u, C, mu, row, square = q.lift([f, 1])
                    q1 = sum(u[D + 1 :])
                    CQ = sum(
                        (abs(u[D + 1 + i]) * 2**i * 3 ** (D - i) for i in range(D + 1))
                    )
                    ck(q1 == F(xs[s] + 1, 2**D), 'q1 == F(xs[s] + 1, 2 ** D)')
                    ck(CQ >= xs[s] + 1, 'CQ >= xs[s] + 1')
                    out.append(
                        dict(
                            M=M,
                            s=s,
                            D=D,
                            L=L,
                            x_s=xs[s],
                            Q1=q1,
                            CQ=CQ,
                            threshold_lower=xs[s] + 1,
                            excess_ratio=CQ / (xs[s] + 1),
                        )
                    )
            s += D
    print('threshold identity checks', len(out), flush=True)
    return out
