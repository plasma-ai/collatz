from tools import Checker

CHECKER = Checker(quiet=True)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


"""Released-window proof checks, threshold transport, and slow H1 tests."""
import json
from fractions import Fraction as F
from audit import qm, ex, HERE, enc, lg, stats, odd_source, reset_source


def released():
    out = []
    for name, phi in [
        ('binary', ex.binary(300)),
        ('burst', ex.burst(300)),
        ('cycle', [2**j for j in range(301)]),
        ('digits', ex.digits(300)),
    ]:
        a = 1
        b = 3 if name == 'cycle' else 27
        j0 = next((j for j in range(1, len(phi)) if phi[j]))
        delta = F(phi[j0]) * F(2, 3) ** j0
        c0 = phi[0]
        K = (a * c0 + b) * (a + F(a * c0 + b, delta))
        for D in [max(j0, 20), 40, 60]:
            q = qm.Quotient(phi, D, D + 1, a, b, 3, (a, 0, b))
            rho = sum((F(z) * F(2, 3) ** j for j, z in enumerate(phi[: D + 1])))
            v0 = [rho, F(1)]
            v1 = [F(c0), F(1)]
            r0 = [F(z, 3**D) for z in phi[: D + 1]] + [F(1, 3**D)] + [F(0)] * D
            r1 = [F(0)] * D + [F(c0, 2**D)] + [F(0)] * D + [F(1, 2**D)]
            ex.pair_check(r0, phi, D, D + 1)
            ex.pair_check(r1, phi, D, D + 1)
            ck(
                q.evaluate(r0) == v0 and q.evaluate(r1) == v1,
                'q.evaluate(r0) == v0 and q.evaluate(r1) == v1',
            )
            C0 = a * rho + b
            C1 = a * c0 + b
            ck(
                ex.dot(q.weights, list(map(abs, r0))) == C0,
                'ex.dot(q.weights, list(map(abs, r0))) == C0',
            )
            ck(
                ex.dot(q.weights, list(map(abs, r1))) == C1,
                'ex.dot(q.weights, list(map(abs, r1))) == C1',
            )
            bound = C0 * C1 / (rho - c0)
            ck(bound <= K, 'bound <= K')
            ck(
                qm.frac(q.metric_matrix.det()) <= bound**2,
                'qm.frac(q.metric_matrix.det()) <= bound ** 2',
            )
            f = -b
            z0 = F(f - c0, rho - c0)
            z1 = F(rho - f, rho - c0)
            pair = [z0 * x + z1 * y for x, y in zip(r0, r1)]
            ck(q.evaluate(pair) == [f, 1], 'q.evaluate(pair) == [f, 1]')
            cost = ex.dot(q.weights, list(map(abs, pair)))
            cap = C1 + abs(f - c0) * (a + 2 * F(C1, delta))
            ck(cost <= cap, 'cost <= cap')
            r = stats(
                q,
                name + '_released',
                f if name == 'cycle' else None,
                1 if name == 'cycle' else None,
            )
            r.update(K=K, det_bound=bound, bank_lift_cost=cost, uniform_bank_bound=cap)
            out.append(r)
    return out


def slow_source(N):
    cs = []
    A = G = j = 0
    ds = []
    gs = []
    block_masses = []
    while len(cs) < N:
        d = max(2, (j + 1).bit_length() - 4)
        nextA = A + d
        nextG = (3**nextA).bit_length() - 1 - nextA
        g = nextG - G
        ck(g >= 1, 'g >= 1')
        mass = F(2**G) * F(2, 3) ** A * (1 - F(2, 3) ** d) * 3
        ck(F(5, 6) < mass <= 3, 'F(5, 6) < mass <= 3')
        cs += [2**G] * d
        ds.append(d)
        gs.append(g)
        block_masses.append(mass)
        A = nextA
        G = nextG
        j += 1
    for j in range(len(ds) - 1):
        ck(ds[j + 1] - ds[j] <= 1, 'ds[j + 1] - ds[j] <= 1')
        ck(
            3 * ds[j + 1] - 2 * (ds[j] + gs[j]) - 3 * ds[j] < 0,
            '3 * ds[j + 1] - 2 * (ds[j] + gs[j]) - 3 * ds[j] < 0',
        )
        ck(3 * ds[j + 1] - 2 * gs[j] > 0, '3 * ds[j + 1] - 2 * gs[j] > 0')
    return (cs, ds, gs, block_masses)


def slow():
    cs, ds, gs, masses = slow_source(600)
    out = []
    for D, L in [(12, 19), (20, 31), (30, 49), (40, 65), (60, 97), (80, 129)]:
        try:
            q = qm.Quotient(cs, D, L, 1, 3, 3, (1, 0, 3))
        except ArithmeticError as err:
            if str(err) != 'full rational evaluation rank':
                raise
            out.append(dict(D=D, L=L, rank_collapse=True))
            print('slow_H1', D, L, 'rank collapse', flush=True)
            continue
        rec = stats(q, 'slow_H1')
        rho = sum((F(z) * F(2, 3) ** j for j, z in enumerate(cs[:L])))
        tau = sum((F(cs[j]) * F(2, 3) ** j for j in range(L - D, L)))
        for v in ex.gauss(q.image, q.metric):
            pair, C, mu, row, sq = q.lift(v)
            CQ = sum((abs(pair[D + 1 + j]) * 2**j * 3 ** (D - j) for j in range(D + 1)))
            ck(
                abs(F(v[0]) - rho * v[1]) <= CQ * tau,
                'abs(F(v[0]) - rho * v[1]) <= CQ * tau',
            )
        v = rec['shortest']
        rec.update(
            rho=rho,
            tau=tau,
            positive_integer_bank_root=v[1] != 0
            and -v[0] % (3 * v[1]) == 0
            and (-F(v[0], 3 * v[1]) > 0),
        )
        out.append(rec)
    pre, _, es = odd_source(27, 100)
    cut = next((k for k in range(60, 99) if es[k] != es[k - 1]))
    extension = pre[:cut] + [2 ** (es[cut - 1] + 1) * c for c in cs]
    q = qm.Quotient(extension, 12, 19, 1, 3, 3, (1, 0, 3))
    same = qm.Quotient(pre, 12, 19, 1, 3, 3, (1, 0, 3))
    ck(
        q.metric_matrix == same.metric_matrix and q.image == same.image,
        'q.metric_matrix == same.metric_matrix and q.image == same.image',
    )
    ck(
        q.common_precision == same.common_precision,
        'q.common_precision == same.common_precision',
    )
    out.append(
        dict(
            prefix_extension_cut=cut,
            e=q.common_precision,
            same_finite_metric=True,
            same_finite_image=True,
            no_infinite_integer_realizer_claimed=True,
        )
    )
    return dict(depth_sample=ds, gap_sample=gs, records=out)


def moved_threshold():
    out = []
    for M in [27, 703, 2**20 - 1]:
        raw, xs, es = odd_source(M, 120)
        starts = [j for j in range(1, 100) if es[j] > es[j - 1]]
        count = 0
        for start in starts:
            ell = 1
            while start + ell < len(es) and es[start + ell] == es[start]:
                ell += 1
            if ell > 12:
                continue
            cut = start - 1
            local = xs[cut]
            D = ell
            L = D + 1
            phi, localxs, _ = odd_source(local, 80)
            T = cut + es[cut]
            S = cut
            E = 2**T * local - 3**S * M
            ck(E >= 0, 'E >= 0')
            a = 2**T
            b0 = 3 * E
            c = 3 ** (S + 1)
            b = b0 + c
            q = qm.Quotient(phi, D, L, a, b, 3, (a, b0, c), T)
            f = -3 * local
            pair, C, mu, row, sq = q.lift([f, 1])
            q1 = sum(pair[D + 1 :])
            CQ = sum((abs(pair[D + 1 + j]) * 2**j * 3 ** (D - j) for j in range(D + 1)))
            ck(q1 == F(localxs[1] + 1, 2**D), 'q1 == F(localxs[1] + 1, 2 ** D)')
            ck(CQ >= localxs[1] + 1, 'CQ >= localxs[1] + 1')
            ck(a * f + b0 + c * M == 0, 'a * f + b0 + c * M == 0')
            out.append(
                dict(
                    M=M,
                    cut_odd=cut,
                    S=S,
                    T=T,
                    E=E,
                    D=D,
                    L=L,
                    x_s=localxs[1],
                    Q1=q1,
                    CQ=CQ,
                    source_cost=C,
                    lower_bound=localxs[1] + 1,
                    excess_ratio=CQ / (localxs[1] + 1),
                )
            )
            count += 1
            if count == 3:
                break
    print('moved threshold exact tests', len(out), flush=True)
    return out


def content_control():
    u = [-3, 1]
    w = [0, 6]
    e = 1
    idx = 9
    mu = 1
    metric = lambda v, z: (
        F(v[0] * z[0], 9) + F((v[0] + 3 * v[1]) * (z[0] + 3 * z[1]), 81)
    )
    uu, vv = ex.gauss([u, w], metric)
    ck(uu == u and vv == w, 'uu == u and vv == w')
    gu = 3
    gw = 18
    common = 3
    ck(ex.oddpart(gw) == 9 > common, 'ex.oddpart(gw) == 9 > common')
    ck(
        abs(ex.determinant(u, w)) == idx * 2**e,
        'abs(ex.determinant(u, w)) == idx * 2 ** e',
    )
    ck(idx % (mu * ex.oddpart(gw)) == 0, 'idx % (mu * ex.oddpart(gw)) == 0')
    u2 = [-3, 1]
    w2 = [2, 2]
    nu = lambda v: F(abs(v[0]) + abs(v[1]), 10)
    ck(abs(ex.determinant(u2, w2)) == 8, 'abs(ex.determinant(u2, w2)) == 8')
    for A in range(-8, 9):
        for B in range(-8, 9):
            if (A or B) and (A + 3 * B) % 8 == 0:
                ck(nu([A, B]) >= F(2, 5), 'nu([A, B]) >= F(2, 5)')
    kappa = nu(u2) * nu(w2) * 200 / 8
    ck(kappa == 4, 'kappa == 4')
    lhs = F(6) / nu([3, 1]) - 1 / nu([1, 0])
    ck(lhs == 5 > kappa / 2, 'lhs == 5 > kappa / 2')
    return dict(
        bank=1,
        f=-3,
        m=1,
        first=u,
        second=w,
        common_3_content=common,
        second_3_content=9,
        idx=idx,
        mu=mu,
        correct_full_content_divisor=9,
        arbitrary_norm_counterexample=dict(
            e=3,
            first=u2,
            second=w2,
            first_norm=nu(u2),
            second_norm=nu(w2),
            volume=200,
            kappa=kappa,
            rho=3,
            Kprime_lhs=lhs,
            Kprime_rhs=kappa / 2,
        ),
    )


def controls():
    out = []
    for name, p, d, g, toll in [
        ('plus', 3, 1, 1, 1),
        ('minus', 3, 2, 1, -1),
        ('five', 5, 2, 3, 7),
    ]:
        phi = [0] * 151
        for j in range(151 // d):
            phi[j * d] = toll * 2 ** (g * j)
        beta = p**d
        q = qm.Quotient(phi, 8, 9, 1, beta, p, (1, 0, beta))
        u, v = ex.gauss([[2**q.common_precision, 0], [-beta, 1]], q.metric)
        ck(u[0] + beta * u[1] == 0, 'u[0] + beta * u[1] == 0')
        t = ex.v2(v[0] + beta * v[1])
        rec = qm.bank_certificate(q, v, 'capture_control_' + name, 1, precision=t)
        ck(
            rec['root_free'] and rec['gain_ratio'] <= 1,
            "rec['root_free'] and rec['gain_ratio'] <= 1",
        )
        out.append(rec)
    return out
