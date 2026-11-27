"""Normal-block identities, full metric transport and projection controls."""

import json
from fractions import Fraction as F
from math import gcd, lcm
from common import c, fast_lattice, diag, excess, line_gen, lg2, require


def vec(row):
    return [c.fq(row[0, j]) for j in range(row.ncols())]


def outer(z, scale):
    return c.qm([[x * y / scale for y in z] for x in z])


def integral_direction(z, S):
    if not any(z):
        return None
    den = lcm(*(F(x).denominator for x in z))
    nums = [int(x * den) for x in z]
    common = gcd(*nums)
    primitive = [x // common for x in nums]
    zz, fac = line_gen(primitive, *S)
    return list(zz)


def cut(f, J, n, a, Y):
    if not c.hankel(f, n):
        return None
    K, I, Q, S = fast_lattice(f, n, a)
    Ps = [[int(K[i, j]) for j in range(n + 1)] for i in range(2)]
    W = c.qm([[p[l] * 2**l * a ** (n - l) for l in range(n + 1)] for p in Ps])
    G = W * W.transpose()
    red = c.gauss([[S[0], S[1]], [0, S[2]]], Q)
    l2 = c.quadratic(red[1], red[1], Q)
    base = a**n * 2 ** J[n - 1]
    Sabs = sum((abs(F(f[k])) * F(2, a) ** k for k in range(n + 1)))
    proj = c.quadratic([Y, 1], [Y, 1], Q.inv())
    gv = gcd(S[0] * Y + S[1], S[2])
    E = 2 * n + J[n - 1]
    require(proj <= (n + 1) * (abs(Y) + Sabs) ** 2, 'projection bound')
    if Y is not None:
        require(gv % 2**E == 0, 'actual-bank binary floor')
        require(l2 * proj >= gv**2, 'second-minimum rational-functional floor')
    return dict(
        n=n,
        K=K,
        I=I,
        Q=Q,
        S=S,
        Ps=Ps,
        W=W,
        G=G,
        red=red,
        l2=l2,
        base=base,
        proj=proj,
        E=E,
        gv=gv,
    )


def pair(f, J, old, new, a, Y, label, formal=False):
    n, nn = (old['n'], new['n'])
    r = nn - n
    Q, Qp = (old['Q'], new['Q'])
    P = diag(f, n)
    s, eps = excess(P, f, n, len(f))
    require(s is not None and r == s + 1, 'successive Padé-block endpoint')
    h_old, h_new = (c.hankel(f, n), c.hankel(f, nn))
    require(
        h_new == (-1) ** (r * (r - 1) // 2) * h_old * F(eps, P[0]) ** r,
        'all-order Padé block determinant law',
    )
    z = c.image(P, c.convolution(P, f, n + 1), n, a)
    N = c.norm2(P, n, a)
    common = outer(z, N)
    D, Dp = (Q.inv(), Qp.inv())
    R, Rp = (D - common, Dp - common)
    require(R.det() == Rp.det() == 0, 'rank-one orthogonal complements')
    require(
        R[0, 0] >= 0 and R[1, 1] >= 0 and (Rp[0, 0] >= 0) and (Rp[1, 1] >= 0),
        'positive complements',
    )
    diff = Dp - D
    require(diff.det() <= 0, 'difference of rank-one complement forms')
    lost = c.quadratic([Y, 1], [Y, 1], R)
    gained = c.quadratic([Y, 1], [Y, 1], Rp)
    require(new['proj'] - old['proj'] == gained - lost, 'exact energy exchange')
    trans = []
    for zz in old['red']:
        e = 0
        while not (
            zz[0] * 2**e % new['S'][0] == 0
            and (zz[1] * 2**e - zz[0] * 2**e // new['S'][0] * new['S'][1]) % new['S'][2]
            == 0
        ):
            e += 1
        ww = [x * 2**e for x in zz]
        cost = c.quadratic(ww, ww, Qp)
        trans.append((ww, cost, e))
    T = max((t[1] for t in trans))
    require(T >= new['l2'], 'image-transport upper bound')
    transported = [t[0] for t in trans]
    trred = c.gauss(transported, Qp)
    trcost = c.quadratic(trred[1], trred[1], Qp)
    dettr = abs(
        transported[0][0] * transported[1][1] - transported[0][1] * transported[1][0]
    )
    index = F(dettr, new['S'][0] * new['S'][2])
    require(
        index.denominator == 1 and c.odd(index.numerator) == 1,
        'pure binary transfer index',
    )
    g_trans = gcd(*(Y * z[0] + z[1] for z in transported))
    value_index = F(g_trans, new['gv'])
    root_index = index / value_index
    require(
        value_index.denominator == root_index.denominator == 1,
        'binary cross-cut index splits into root and value indices',
    )
    saturation = [trcost]
    small = trred
    for step in range(c.v2(index.numerator)):
        choices = []
        for uv in ((1, 0), (0, 1), (1, 1)):
            half = [F(uv[0] * small[0][j] + uv[1] * small[1][j], 2) for j in range(2)]
            if any((x.denominator != 1 for x in half)):
                continue
            half = [int(x) for x in half]
            al, be, ga = new['S']
            if half[0] % al or (half[1] - half[0] // al * be) % ga:
                continue
            basis = [half, small[1]] if uv[0] else [small[0], half]
            reduced = c.gauss(basis, Qp)
            choices.append((c.quadratic(reduced[1], reduced[1], Qp), reduced))
        require(choices, 'nontrivial binary quotient supplies a half vector')
        val, small = min(choices, key=lambda x: x[0])
        require(
            val <= saturation[-1], 'intermediate superlattice cannot enlarge lambda2'
        )
        saturation.append(val)
    require(
        saturation[-1] == new['l2'], 'binary enlargement recovers full second minimum'
    )
    projected = []
    for zz in old['red']:
        p = vec(c.qm([zz]) * old['I'].inv() * c.qm(old['Ps']))
        embedded = [F(0)] * r + [x / 2**r for x in p]
        b = [c.dot(embedded, pp, nn, a) for pp in new['Ps']]
        coeff = c.qm([b]) * new['G'].inv()
        ww = vec(coeff * new['I'])
        raw = c.quadratic(ww, ww, Qp)
        require(raw <= c.quadratic(zz, zz, Q), 'contractive real projection')
        paid = integral_direction(ww, new['S'])
        projected.append((paid, None if paid is None else c.quadratic(paid, paid, Qp)))
    independent = (
        all((p[0] is not None for p in projected))
        and projected[0][0][0] * projected[1][0][1]
        != projected[0][0][1] * projected[1][0][0]
    )

    def rate(sq):
        return (lg2(sq) / 2 - lg2(new['base'])) / nn

    def passes(sq):
        return sq**5 <= new['base'] ** 10 * 2 ** (4 * nn)

    row = dict(
        label=label,
        a=a,
        Y=Y,
        old=n,
        new=nn,
        block=r,
        update_det_sign=0 if diff.det() == 0 else -1,
        energy_sign=(gained > lost) - (gained < lost),
        proj_ratio=str(new['proj'] / old['proj'])
        if n <= 8
        else lg2(new['proj'] / old['proj']),
        gain_loss_ratio=None if not lost else lg2(gained / lost) if gained else '-inf',
        old_root_first=Y * old['red'][0][0] + old['red'][0][1] == 0,
        new_root_first=Y * new['red'][0][0] + new['red'][0][1] == 0,
        exact_r2=rate(new['l2']),
        image_transport_rate=rate(T),
        image_transport_pass=passes(T),
        binary_costs=[t[2] for t in trans],
        image_reduced_rate=rate(trcost),
        binary_index=c.v2(index.numerator),
        binary_value_index=c.v2(value_index.numerator),
        binary_root_index=c.v2(root_index.numerator),
        binary_steps_to_pass=next(
            (j for j, x in enumerate(saturation) if passes(x)), None
        ),
        binary_rate_path=[rate(x) for x in saturation],
        projection_independent=independent,
        projection_paid_rate=rate(max((p[1] for p in projected)))
        if independent
        else None,
        projection_paid_pass=passes(max((p[1] for p in projected)))
        if independent
        else False,
        v2g_excess=c.v2(new['gv']) - new['E'],
    )
    if not formal:
        pick = (
            new['red'][0] if Y * new['red'][0][0] + new['red'][0][1] else new['red'][1]
        )
        nu2 = c.quadratic(pick, pick, Qp)
        floor_ratio = nu2 * new['proj'] / new['gv'] ** 2
        require(floor_ratio >= 1, 'exact sharp floor')
        if row['new_root_first']:
            require(floor_ratio <= F(4, 3), 'root-first sharp constant')
        row['nu_over_sharp_squared'] = (
            str(floor_ratio) if nn <= 8 else float(floor_ratio)
        )
    if n <= 8:
        row['update_matrix'] = [
            [str(c.fq(diff[i, j])) for j in range(2)] for i in range(2)
        ]
        row['source'] = f[: 2 * nn + 1]
        row['clock'] = J[: 2 * nn + 1]
    return row


def run(f, J, ns, a, Y, label, formal=False):
    old = None
    for n in ns:
        if not c.hankel(f, n):
            continue
        if formal:
            K, I, Q, S = fast_lattice(f, n, a)
            Ps = [[int(K[i, j]) for j in range(n + 1)] for i in range(2)]
            W = c.qm([[p[l] * 2**l * a ** (n - l) for l in range(n + 1)] for p in Ps])
            red = c.gauss([[S[0], S[1]], [0, S[2]]], Q)
            new = dict(
                n=n,
                K=K,
                I=I,
                Q=Q,
                S=S,
                Ps=Ps,
                W=W,
                G=W * W.transpose(),
                red=red,
                l2=c.quadratic(red[1], red[1], Q),
                base=a**n * 2 ** J[n - 1],
                proj=c.quadratic([Y, 1], [Y, 1], Q.inv()),
                E=2 * n + J[n - 1],
                gv=gcd(S[0] * Y + S[1], S[2]),
            )
        else:
            new = cut(f, J, n, a, Y)
        if old is not None:
            s, _ = excess(diag(f, old['n']), f, old['n'], len(f))
            if s is not None and n == old['n'] + s + 1:
                print(
                    json.dumps(pair(f, J, old, new, a, Y, label, formal), default=str),
                    flush=True,
                )
        old = new
