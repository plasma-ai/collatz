"""Exploratory Haar quadrature of the literal-density L3753 update.

Fixed actual source 41, complete cuts 2, 8, 10. Joint characters w,
eta_1,eta_2 are independent (private primes 7 and 61, with the time/2/3
coordinates). Both new heads thus have kappa=0. Midpoint torus quadrature
is a diagnostic, NOT a certified Haar bound or proof of an H1 estimate.
"""
import json
from pathlib import Path

import numpy as np
from scipy.special import logsumexp
from scipy.optimize import brentq, minimize


def D(w, L):
    return sum(w**j for j in range(L))


def delta(B, P):
    W = 1 + abs(B)**2
    U = abs(P)**2
    Lam = (W + U + np.sqrt((W - U)**2 + 4 * U)) / 2
    return np.log(Lam / W)


def update(g, density):
    g, density = np.broadcast_arrays(g, density)
    gb = g.mean()
    oldE = density.mean()
    lognu = np.log(density.ravel())
    lognu -= logsumexp(lognu)
    flat = g.ravel()

    def price(theta):
        return theta * gb + logsumexp(lognu + (1 - theta) * flat)

    def derivative(theta):
        z = lognu + (1 - theta) * flat
        return gb - np.dot(np.exp(z - logsumexp(z)), flat)

    lo, hi = -1.0, 2.0
    while derivative(lo) > 0:
        lo *= 2
    while derivative(hi) < 0:
        hi *= 2
    theta = brentq(derivative, lo, hi)
    newdensity = density * np.exp(theta * gb + (1 - theta) * g)
    return newdensity, dict(old_energy=float(oldE), baseline=float(gb),
                            theta=float(theta), optimized_price=float(price(theta)),
                            theta_one_price=float(gb),
                            new_energy=float(newdensity.mean()))


def trial(M):
    w = np.exp(2j * np.pi * (np.arange(M) + .5) / M)
    eta = w.copy()
    B0 = D(w, 2)
    h0 = (1 - w) * (1 + (w + w*w) / 3)
    density0 = abs(h0)**2 * (1 + abs(B0)**2)
    if abs(density0.mean() - 10 / 3) > 1e-10:
        raise RuntimeError("lost complete seed energy")
    g1 = delta(B0, D(w, 6))
    density1, row1 = update(g1, density0)
    # S1 W1 is exactly density1(w), uniform in the newly added eta.
    B1 = B0[:, None] + eta[None, :] * D(w, 6)[:, None]
    g2 = delta(B1, D(w, 2)[:, None])
    density2, row2 = update(g2, density1[:, None])
    # Retune both old-variable tilts at once, keeping the original density.
    gs = np.stack(np.broadcast_arrays(g1[:, None], g2), axis=-1).reshape(-1, 2)
    means = gs.mean(axis=0)
    lognu0 = np.log(np.broadcast_to(density0[:, None], g2.shape).ravel())
    lognu0 -= logsumexp(lognu0)

    def joint(theta):
        z = lognu0 + gs @ (1 - theta)
        logZ = logsumexp(z)
        grad = means - np.exp(z - logZ) @ gs
        return float(theta @ means + logZ), grad

    opt = minimize(joint, np.array([row1['theta'], row2['theta']]), jac=True,
                   method='BFGS', options=dict(gtol=1e-10))
    cost, gradient = joint(opt.x)
    if np.max(abs(gradient)) > 1e-7:
        raise RuntimeError('joint numerical stationarity failed')
    M0 = float(np.log((3 + np.sqrt(5)) / 2))
    initial_gap = float(np.log(10 / 3) - M0)
    if cost < means.sum() - initial_gap - 1e-8:
        raise RuntimeError('violated Jensen price floor')
    return dict(grid=M, cuts=[2, 8, 10], rows=[row1, row2],
                final_energy=float(density2.mean()),
                joint_theta=opt.x.tolist(), joint_price=cost,
                joint_energy=float((10 / 3) * np.exp(cost)),
                initial_jensen_gap=initial_gap,
                mass_based_price_floor=float(means.sum() - initial_gap),
                status="exploratory quadrature only")


def main():
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    rows = [trial(M) for M in (128, 256, 512)]
    (Path(__file__).resolve().parents[1] / 'output' / 'independent_tilts.json').write_text(json.dumps(rows, indent=2) + "\n")
    for row in rows:
        print(json.dumps(row))


if __name__ == "__main__":
    main()
