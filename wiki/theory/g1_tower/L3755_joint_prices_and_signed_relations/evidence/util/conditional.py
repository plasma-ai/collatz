"""Complete same-source conditional prices with the literal inherited density.

Integer Hermite fibre orders and finite-root identities are exact. Prices,
tilts and Haar means are exploratory Sobol quadrature, NOT certified bounds.
No sample normalization is claimed to be the true Haar normalization.
"""
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import brentq, minimize
from scipy.special import logsumexp
from scipy.stats import qmc
from sympy import Matrix, factorint
from sympy.matrices.normalforms import hermite_normal_form


def require(p, why):
    if not p:
        raise RuntimeError(why)


def blocks(n, a, c, count):
    x, time, out = n, 0, []
    while len(out) < count:
        v = (a - 2) * x + c
        require(v > 0, 'positive shifted domain')
        j = (v & -v).bit_length() - 1
        out.append((time, v, j + 1))
        u = v >> j
        nxt = (a**j * u + c) // 2
        require(2 * nxt - a**j * u == c, 'unit equation')
        # Check every actual step, not only the accelerated endpoint.
        for _ in range(j):
            require(x % 2 == 1, 'odd branch')
            x = (a * x + c) // 2
        require(x % 2 == 0, 'even branch')
        x //= 2
        require((a - 2) * x + c == nxt, 'actual endpoint')
        time += j + 1
    return out


def lattice(bs, a):
    facts = [{int(p): int(e) for p, e in factorint(v).items()} for _, v, _ in bs]
    af = {int(p): int(e) for p, e in factorint(a).items()}
    primes = sorted({2, *af, *(p for f in facts for p in f)})
    w = Matrix([1] + [af.get(p, 0) - (p == 2) for p in primes])
    H = hermite_normal_form(w)
    cols, rows = [w], []
    for j, (t, v, L) in enumerate(bs[1:], 1):
        col = Matrix([t] + [facts[j].get(p, 0) - facts[0].get(p, 0) for p in primes])
        row = dict(head=j, time=t, value=v, L=L)
        try:
            coord, free = H.gauss_jordan_solve(col)
            require(free.rows == 0, 'basis coordinates unique')
            m = reduce(lcm, [int(x.q) for x in coord], 1)
            z = [int(m * x) for x in coord]
            require(H * Matrix(z) == m * col, 'root power certificate')
            require(gcd(m, reduce(gcd, map(abs, z), 0)) == 1, 'minimal order')
            row.update(m=m, basis_before=[list(map(int, H[:, k])) for k in range(H.cols)],
                       integer_coordinates=z)
        except ValueError:
            require(Matrix.hstack(H, col).rank() == H.cols + 1, 'independent head')
            row.update(m=None)
        H = hermite_normal_form(Matrix.hstack(H, col))
        row['rank'] = H.cols
        cols.append(col)
        rows.append(row)
    return primes, np.array([list(col) for col in cols], dtype=float), rows


def D(w, L):
    return sum(w**j for j in range(L))


def fit_one(g, logdensity):
    gb = g.mean()
    ln = logdensity - logsumexp(logdensity)

    def value_derivative(theta):
        z = ln + (1 - theta) * g
        lz = logsumexp(z)
        return theta * gb + lz, gb - np.dot(np.exp(z - lz), g)

    lo, hi = -1.0, 2.0
    while value_derivative(lo)[1] > 0:
        lo *= 2
    while value_derivative(hi)[1] < 0:
        hi *= 2
    th = brentq(lambda x: value_derivative(x)[1], lo, hi)
    value, derivative = value_derivative(th)
    return th, float(value), logdensity + th * gb + (1 - th) * g


def fit_joint(G, logdensity0, initial):
    means = G.mean(axis=0)
    ln = logdensity0 - logsumexp(logdensity0)

    def fun(th):
        z = ln + G @ (1 - th)
        logZ = logsumexp(z)
        return float(th @ means + logZ), means - np.exp(z - logZ) @ G

    opt = minimize(fun, initial, jac=True, method='BFGS',
                   options=dict(gtol=2e-8, maxiter=250))
    cost, grad = fun(opt.x)
    return dict(theta=opt.x.tolist(), price=cost,
                gradient_max=float(max(abs(grad))), iterations=int(opt.nit),
                optimizer_success=bool(opt.success))


def case(n, a, c, count, power, seed, joint_cuts):
    bs = blocks(n, a, c, count)
    primes, cols, orders = lattice(bs, a)
    U = qmc.Sobol(d=len(primes) + 1, scramble=True, seed=seed).random_base2(power)
    phases = 2 * np.pi * (U @ cols.T)
    w = np.exp(1j * phases[:, 0])
    oldB = D(w, bs[0][2])
    L0 = bs[0][2]
    alpha = 1 / (3 if L0 == 2 else 4)
    # For L0>=2, this covariance seed has log normalization zero.
    require(L0 >= 2, 'seed domain')
    h0 = (1 - w) * (1 + alpha * (w + w**L0))
    W0 = 1 + abs(oldB)**2
    logf0 = np.log(abs(h0)**2 * W0)
    exactE0 = 4 - 2 * alpha
    sample_logE0 = float(logsumexp(logf0) - np.log(len(w)))
    logf = logf0.copy()
    G, rows, greedy_thetas, joints = [], [], [], []
    M0 = float(np.log(W0).mean())
    for j, row in enumerate(orders, 1):
        eta = np.exp(1j * phases[:, j])
        P = D(w, row['L'])
        W = 1 + abs(oldB)**2
        u = abs(P)**2
        Lam = (W + u + np.sqrt((W - u)**2 + 4 * u)) / 2
        q = oldB.conjugate() * P / Lam
        require(np.max(abs(q)) < 1, 'conditional factor stable')
        delta = np.log(Lam / W)
        if row['m'] is None:
            kap = np.zeros_like(delta)
        else:
            m = row['m']
            kap = (2 / m) * np.log1p(-(-q)**m * eta**m).real
            for ii in range(4):
                roots = eta[ii] * np.exp(2j * np.pi * np.arange(m) / m)
                actual = np.mean(np.log(1 + abs(oldB[ii] + roots * P[ii])**2))
                require(abs(actual - np.log(Lam[ii]) - kap[ii]) < 1e-9,
                        'finite-root conditional identity')
        g = delta + kap
        newB = oldB + eta * P
        inc = np.log((1 + abs(newB)**2) / W)
        if row['m'] == 1:
            require(np.max(abs(inc - g)) < 1e-9, 'order-one pointwise identity')
        Eold = float(np.exp(logsumexp(logf) - np.log(len(w))))
        weighted_kap = float(np.dot(np.exp(logf - logsumexp(logf)), kap))
        th, cost, logfnew = fit_one(g, logf)
        Enew = float(np.exp(logsumexp(logfnew) - np.log(len(w))))
        require(abs(np.log(Enew / Eold) - cost) < 1e-10, 'literal-density price')
        G.append(g)
        greedy_thetas.append(th)
        rows.append(dict(head=j, time=row['time'], cut=row['time'] + row['L'],
                         m=row['m'], delta=float(delta.mean()), kappa=float(kap.mean()),
                         inherited_weighted_kappa=weighted_kap,
                         gmean=float(g.mean()), actual_mass_increment=float(inc.mean()),
                         theta=float(th), price=cost, Eold=Eold, Enew=Enew,
                         actual_mass=float(np.log(1 + abs(newB)**2).mean())))
        logf, oldB = logfnew, newB
        if j + 1 in joint_cuts:
            joint = fit_joint(np.stack(G, axis=1), logf0, np.array(greedy_thetas))
            joint.update(blocks=j + 1, N=row['time'] + row['L'],
                         greedy_price=float(np.log(Enew) - sample_logE0),
                         all_ones_price=float(sum(x.mean() for x in G)),
                         initial_jensen_deficit_estimate=float(np.log(exactE0) - M0),
                         energy=float(np.exp(sample_logE0 + joint['price'])),
                         exact_seed_scaled_energy=float(exactE0 * np.exp(joint['price'])))
            require(joint['price'] <= joint['greedy_price'] + 1e-8,
                    'joint fit improves the same discrete price')
            joints.append(joint)
            print('joint', n, power, joint['blocks'], joint['energy'],
                  joint['gradient_max'], flush=True)
    return dict(n=n, a=a, c=c, blocks=bs, primes=primes, orders=orders,
                sample_power=power, sample_seed=seed, exact_seed_energy=exactE0,
                sample_seed_energy=float(np.exp(logsumexp(logf0) - np.log(len(w)))),
                sample_initial_mass=M0, prices=rows, joint=joints,
                certified_haar_bounds=False,
                note='Sample means center numerical weights; true normalization requires true Haar means.')


def main():
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    rows = [case(27, 3, 1, 42, power, seed, {18, 24, 25, 29, 34, 42})
            for power, seed in ((15, 1815), (16, 1816))]
    rows += [case(n, a, c, 24, 14, seed, {12, 24})
             for n, a, c, seed in ((1, 3, 1, 1821), (5, 3, -1, 1825),
                                   (13, 5, 1, 1833))]
    out = (Path(__file__).resolve().parents[1] / 'output' / 'cumulative_prices.json')
    out.write_text(json.dumps(rows, indent=2) + '\n')
    for case_ in rows:
        print('source', case_['n'], case_['a'], case_['c'], 'samples', 2**case_['sample_power'])
        for row in case_['prices']:
            if row['m'] is not None:
                print(row['time'], row['m'], row['delta'], row['kappa'],
                      row['inherited_weighted_kappa'], row['gmean'], row['price'])


if __name__ == '__main__':
    main()
