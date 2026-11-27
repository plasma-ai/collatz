"""Exact pd/kernel and polynomial identities; exploratory multiplier fits.

No finite trajectory here certifies divergence or infinite H2. Complete basin
and signed cycles are checked through one entire eventual period. Multiplier
fits use floating point and certify no bound; exact polynomial checks do.
"""

import itertools
import math
from collections import Counter
from fractions import Fraction

import numpy as np


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def orbit(n, count, a=3, c=1):
    out = [n]
    for _ in range(count - 1):
        x = out[-1]
        out.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return out


def v2(x):
    require(x != 0, "v2(0) is not finite")
    return (abs(x) & -abs(x)).bit_length() - 1


def B(v):
    # beta_q=1/((q+1)(q+2)), q>=0; diagonal is 1.
    return Fraction(v + 1, v + 2)


def gram(x, y):
    return Fraction(1) if x == y else B(v2(x - y))


def complete_pd(xs, preperiod, period, k):
    require(xs[preperiod : preperiod + period] == xs[preperiod + period : preperiod + 2 * period], "cycle mismatch")
    d = v2(xs[k] + 1)
    # Check first representatives of every periodic tail position, then the
    # right side of the pd inequality increases on later representatives.
    return all(v2(xs[t] + 1) <= d + (2 * (t - k)) // 3
               for t in range(k, max(k, preperiod) + period))


def plus(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
        if out[k] == 0:
            del out[k]
    return out


def neg(a):
    return {k: -v for k, v in a.items()}


def mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, 0) + x * y
    return {k: v for k, v in out.items() if v}


def psum(items):
    out = {}
    for item in items:
        out = plus(out, item)
    return out


def conv(a, b, n):
    return [psum(mul(a[i], b[k - i]) for i in range(k + 1)
                 if i < len(a) and k - i < len(b)) for k in range(n)]


def determinant(a):
    n = len(a)
    out = {}
    for p in itertools.permutations(range(n)):
        term = {0: (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))}
        for i in range(n):
            term = mul(term, a[i][p[i]])
        out = plus(out, term)
    return out


def ppower(a, n):
    out = {0: 1}
    for _ in range(n):
        out = mul(out, a)
    return out


def fit_multiplier(xs, max_lag):
    """Minimize ||h F_N||_H2^2 + ||h||_H2^2, h00=1.

    Candidate coordinates are all nonnegative realized graph translations
    (k,delta), 1<=k<=max_lag. The full product includes both endpoints.
    Its Gram and right side are exact integer overlap counts; only solving
    the positive definite linear system and reporting norms is floating point.
    """
    n = len(xs)
    hist = {}
    for lag in range(-max_lag, max_lag + 1):
        hist[lag] = Counter(xs[t + lag] - xs[t] for t in range(max(0, -lag), min(n, n - lag)))
    coords = [(k, d) for k in range(1, max_lag + 1) for d in sorted(hist[k]) if d >= 0]
    p = len(coords)
    a = np.empty((p, p), dtype=float)
    rhs = np.array([hist[k][d] for k, d in coords], dtype=float)
    for i, (ki, di) in enumerate(coords):
        for j, (kj, dj) in enumerate(coords):
            a[i, j] = hist[ki - kj][di - dj]
        a[i, i] += 1.0
    coeff = -np.linalg.solve(a, rhs) if p else np.empty(0)
    h_energy = 1.0 + float(coeff @ coeff)
    total = n + 1.0 + 2 * float(rhs @ coeff) + float(coeff @ a @ coeff)
    # A reproducible, finite coefficient witness for the optimization.
    product = {(t, x): 1.0 for t, x in enumerate(xs)}
    for (k, d), value in zip(coords, coeff):
        for t, x in enumerate(xs):
            key = (t + k, x + d)
            product[key] = product.get(key, 0.0) + float(value)
    direct_energy = sum(x * x for x in product.values())
    require(abs(direct_energy + h_energy - total) < 1e-7 * max(1.0, total), "overlap Gram mismatch")
    return dict(n=n, max_lag=max_lag, variables=p, numerator_energy=direct_energy,
                multiplier_h2_sq=h_energy, multiplier_l1_bound=1.0 + float(np.abs(coeff).sum()),
                normal_equation_residual=float(np.linalg.norm(a @ coeff + rhs)) if p else 0,
                coefficients=[dict(time=k, value=d, coefficient=float(v)) for (k, d), v in zip(coords, coeff)])



def run_checks():
    out = {}
    rows = []
    for j in range(2, 13):
        n = (4**j - 1) // 3
        xs = orbit(n, 2 * j + 6)
        require(complete_pd(xs, 2 * j, 2, 0), "basin initial pd")
        require(complete_pd(xs, 2 * j, 2, 1), "basin next pd")
        old = 2 + 2 * gram(xs[0], xs[1])
        new = 2 + 2 * gram(xs[1], xs[2])
        require(new > old and v2(xs[1] - xs[2]) == 2 * j - 2, "pd-pair counterexample")
        # Both later even powers have identical log ratio under T. Gaussian phi
        # therefore cannot repair the changed dyadic Gram entry.
        delta = (gram(xs[1], xs[2]) - gram(xs[2], xs[3])) * Fraction(1)
        require(delta > 0, "equal-parity Gram change")
        rows.append(dict(j=j, seed=n, initial_pd=True, next_pd=True,
                         norm_sq=str(old), shifted_norm_sq=str(new),
                         gaussian_difference_witness=float(2 * delta) * math.exp(-math.log(2)**2)))
    out["pd_kernel_exact"] = rows

    xs = orbit(3, 18)
    require(xs[5:] == orbit(1, 13), "seed 3 tail")
    anchored = (-1) ** xs[0] - (-1) ** xs[2]
    require(anchored == -2 and all(xs[t] == xs[t + 2] for t in range(5, 16)), "time averaging counterexample")
    out["averaged_kernel_exact"] = dict(seed=3, polynomial="1-s^2", anchored_observation=anchored, averaged_norm_sq=0)

    exact_count = 0
    fixtures = [orbit(3, 9), orbit(5, 9, c=-1), orbit(7, 9, a=5), [2**t for t in range(9)], list(range(1, 10))]
    h = [{0: 1, 1: 1}, {0: -2, 2: 1}, {3: 1}, {1: -1}]
    for xs in fixtures:
        f = [{x: 1} for x in xs]
        g = conv(h, f, 9)
        hg = conv(h, g, 9)
        for n in range(1, 5):
            H = [[f[i+j] for j in range(n)] for i in range(n)]
            D = [[psum(mul(mul(h[k], h[l]), f[i+j-k-l])
                        for k in range(min(i+1, len(h)))
                        for l in range(min(j+1, len(h)))) for j in range(n)] for i in range(n)]
            for i in range(n):
                for j in range(n):
                    alpha_ij = psum(mul(h[k], g[i+j-k]) for k in range(min(i+1, len(h))))
                    alpha_ji = psum(mul(h[k], g[i+j-k]) for k in range(min(j+1, len(h))))
                    require(D[i][j] == plus(plus(alpha_ij, alpha_ji), neg(hg[i+j])), "two-sided filter identity")
            require(determinant(D) == mul(ppower(h[0], 2*n), determinant(H)), "filtered determinant identity")
            exact_count += 1
    out["polynomial_filter_identities"] = dict(fixtures=len(fixtures), checked_matrices=exact_count, maximum_size=4)

    rows = []
    for r in range(1, 13):
        n = 8**r - 5
        xs = orbit(n, 3*r+1)
        require([x % 2 for x in xs[:3*r]] == [1,1,0]*r, "110 prefix")
        deltas = []
        for j in range(r):
            delta = xs[3*j+3] - xs[3*j]
            require(delta == (xs[3*j] + 5)//8 and delta == 9**j * 8**(r-j-1), "110 translation")
            deltas.append(delta)
        require(len(set(deltas)) == r, "distinct translation exponents")
        rows.append(dict(r=r, seed=n, deltas=deltas, product_hinf_norm=2**r,
                         constant_after_normalization=1/(2**r), first_time_coefficient_h2_sq=r))
    out["return_product_exact"] = rows

    fit_rows = {}
    for name, make in [
        ("basin_j3", lambda n: orbit(21,n)),
        ("ternary_3", lambda n: orbit(3,n)),
        ("ternary_27", lambda n: orbit(27,n)),
        ("signed_cycle_5", lambda n: orbit(5,n,c=-1)),
        ("quinary_7_finite", lambda n: orbit(7,n,a=5)),
        ("translation_graph", lambda n: list(range(1,n+1))),
        ("doubling_graph", lambda n: [2**t for t in range(n)]),
    ]:
        fit_rows[name] = []
        for n in (8,16,24,32):
            fit_rows[name].append(fit_multiplier(make(n), n-1))
    out["finite_multiplier_fits"] = fit_rows

    return out
