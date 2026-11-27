"""Exact checks and finite diagnostics for the Hardy multiplier construction.

No finite orbit test establishes divergence or a uniform analytic bound.
No floating point calculation is a proof of a Hardy-space assertion.
"""

import itertools
from collections import Counter
from fractions import Fraction

import numpy as np
from mpmath import iv


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def orbit(n, count, a=3, c=1):
    xs = [n]
    for _ in range(count - 1):
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return xs


def add(*polys):
    ans = Counter()
    for p in polys:
        for k, v in p.items():
            ans[k] += v
    return {k: v for k, v in ans.items() if v}


def mul(p, q):
    ans = Counter()
    for k, v in p.items():
        for j, w in q.items():
            ans[k + j] += v * w
    return {k: v for k, v in ans.items() if v}


def neg(p):
    return {k: -v for k, v in p.items()}


def convolution(h, f, count):
    return [add(*(mul(h[k], f[t-k]) for k in range(t+1)
                  if k < len(h) and t-k < len(f))) for t in range(count)]


def determinant(matrix):
    ans = {}
    n = len(matrix)
    for perm in itertools.permutations(range(n)):
        sign = (-1) ** sum(perm[i] > perm[j] for i in range(n) for j in range(i+1, n))
        term = {0: sign}
        for i, j in enumerate(perm):
            term = mul(term, matrix[i][j])
        ans = add(ans, term)
    return ans


def power(p, exponent):
    out = {0: 1}
    for _ in range(exponent):
        out = mul(out, p)
    return out


def eval_poly(p, z):
    return sum(v * z**k for k, v in p.items())



def run_checks(direct_fits):
    out = {}
    fixtures = [orbit(3, 13), orbit(21, 13), orbit(27, 13),
                orbit(5, 13, c=-1), orbit(7, 13, a=5),
                list(range(1, 14)), [2**t for t in range(13)]]
    h = [{0: 1, 2: 1}, {1: -1, 3: 2}, {0: 2}, {2: -3}, {1: 1}, {0: -1}]
    counts = dict(bezout_entries=0, determinants=0, nuclear_bounds=0)
    for xs in fixtures:
        f = [{x: 1} for x in xs]
        g = convolution(h, f, 13)
        padded_h = h + [{}] * (13-len(h))
        for n in range(1, 6):
            d = [[add(*(mul(mul(h[k], h[l]), f[i+j-k-l])
                             for k in range(min(i+1, len(h)))
                             for l in range(min(j+1, len(h)))))
                  for j in range(n)] for i in range(n)]
            for i in range(n):
                for j in range(n):
                    # D = H_g T_h^transpose - H_h T_g^transpose + h g^transpose.
                    rhs = add(
                        *(mul(g[i+r], padded_h[j-r]) for r in range(j+1)),
                        *(neg(mul(padded_h[i+r], g[j-r])) for r in range(j+1)),
                        mul(padded_h[i], g[j]))
                    require(d[i][j] == rhs, "Bezout identity failed")
                    counts["bezout_entries"] += 1
            expected = mul(power(h[0], 2*n), determinant([[f[i+j] for j in range(n)] for i in range(n)]))
            require(determinant(d) == expected, "determinant factorization failed")
            counts["determinants"] += 1
            for theta in (0.0, 0.137, 1.2):
                z = np.exp(1j * theta)
                hh = np.array([[eval_poly(padded_h[i+j], z) for j in range(n)] for i in range(n)])
                hg = np.array([[eval_poly(g[i+j], z) for j in range(n)] for i in range(n)])
                th = np.array([[eval_poly(padded_h[i-j], z) if i >= j else 0 for j in range(n)] for i in range(n)])
                tg = np.array([[eval_poly(g[i-j], z) if i >= j else 0 for j in range(n)] for i in range(n)])
                hc = np.array([eval_poly(padded_h[i], z) for i in range(n)])
                gc = np.array([eval_poly(g[i], z) for i in range(n)])
                dd = np.array([[eval_poly(d[i][j], z) for j in range(n)] for i in range(n)])
                bound = np.linalg.norm(hg) * np.linalg.norm(th) + np.linalg.norm(hh) * np.linalg.norm(tg) + np.linalg.norm(hc) * np.linalg.norm(gc)
                nuclear = float(np.linalg.svd(dd, compute_uv=False).sum())
                require(nuclear <= bound + 1e-8 * max(1, bound), "nuclear bound failed")
                require(abs(np.linalg.det(dd))**(1/n) <= nuclear/n + 1e-7 * max(1, nuclear/n), "determinant/nuclear bound failed")
                counts["nuclear_bounds"] += 1
    out["bezout_exact_and_numerical"] = counts


    def overlap_stats(xs):
        n = len(xs)
        hist = {(k, d): count
                for k in range(1, n)
                for d, count in Counter(xs[t+k]-xs[t] for t in range(n-k)).items()
                if d >= 0}
        rmax = max(hist.values(), default=0)
        pair_sums = Counter((t+j, x+y) for t, x in enumerate(xs) for j, y in enumerate(xs))
        fourth = sum(v*v for v in pair_sums.values())
        # PZ at half the mean: mass >= N^2/(4 fourth).
        return dict(n=n, max_positive_translation_overlap=rmax,
                    sum_squared_positive_overlaps=sum(v*v for v in hist.values()),
                    fourth_moment=fourth,
                    entropy_lower_log_coefficient=str(Fraction(n*n, 4*fourth)))


    cases = {"basin_21": lambda n: orbit(21, n),
             "ternary_3": lambda n: orbit(3, n),
             "ternary_27": lambda n: orbit(27, n),
             "signed_cycle_5": lambda n: orbit(5, n, c=-1),
             "quinary_7_finite": lambda n: orbit(7, n, a=5),
             "translation": lambda n: list(range(1, n+1)),
             "doubling": lambda n: [2**t for t in range(n)]}
    out["translation_dual_and_entropy"] = {
        name: [overlap_stats(make(n)) for n in (8, 16, 32, 64, 96, 128)]
        for name, make in cases.items()}
    for row in out["translation_dual_and_entropy"]["doubling"]:
        n = row["n"]
        require(row["max_positive_translation_overlap"] == 1, "doubling translation multiplicity")
        require(row["fourth_moment"] == 2*n*n-n, "doubling additive energy")

    fits = direct_fits
    aliases = {"basin_j3": "basin_21", "translation_graph": "translation", "doubling_graph": "doubling"}
    dual_checks = 0
    for name, rows in fits.items():
        make = cases.get(aliases.get(name, name))
        if make is None:
            continue
        for row in rows:
            n = row["n"]
            rmax = overlap_stats(make(n))["max_positive_translation_overlap"]
            low = max(0, n - (row["multiplier_l1_bound"]-1)*rmax)**2/n
            require(row["numerator_energy"] + 1e-8 >= low, "l1 dual lower bound")
            dual_checks += 1
    out["l1_dual_fit_checks"] = dual_checks


    def shifted_poly(p, delta):
        return {k+delta: v for k, v in p.items()}


    def transfer(p, a, c):
        ans = Counter()
        for x, v in p.items():
            require(x >= 1, "positive exponent required")
            ans[x//2 if x % 2 == 0 else (a*x+c)//2] += v
        return {k: v for k, v in ans.items() if v}


    commutators = 0
    poly = {x: (-1)**x * (x % 3 + 1) for x in range(1, 19)}
    for a, c in ((3, 1), (3, -1), (5, 1)):
        even = {x: v for x, v in poly.items() if x % 2 == 0}
        odd = {x: v for x, v in poly.items() if x % 2}
        for m in range(1, 9):
            left = transfer(shifted_poly(poly, 2*m), a, c)
            right = add(shifted_poly(transfer(even, a, c), m),
                        shifted_poly(transfer(odd, a, c), a*m))
            require(left == right, "even translation transfer")
            commutators += 1
    out["even_translation_transfer_exact"] = commutators


    def projector(p, m):
        modulus = 1 << m
        return {x: v for x, v in p.items() if (x+1) % modulus == 0}


    leak = []
    for delta in range(1, 25):
        m = (delta+1).bit_length() + 3
        x = (1 << m) - 1 - delta
        require(not projector({x: 1}, m), "input must satisfy projector restriction")
        require(projector({x+delta: 1}, m) == {x+delta: 1}, "shift leakage witness")
        leak.append(dict(delta=delta, depth=m, positive_input=x))
    out["projector_commutation_counterexamples"] = leak


    def closure_fit(xs, rounds=5, batch=16):
        """Greedy finite extensions in the nonnegative translation component.

        A free-coordinate residual gives the valid bound E_full >= E_fit-||r||^2,
        because I+M_F^* M_F >= I. All coefficients of each numerator are retained.
        This is a finite floating calculation, not a certified uniform estimate.
        """
        n = len(xs)
        R = Counter((j-i, y-x) for i, x in enumerate(xs) for j, y in enumerate(xs))
        coords = sorted(z for z in R if z != (0, 0) and z[0] >= 0 and z[1] >= 0)
        history = []
        for step in range(rounds+1):
            a = np.array([[R[(ki-kj, di-dj)] + int(i == j)
                           for j, (kj, dj) in enumerate(coords)]
                          for i, (ki, di) in enumerate(coords)], dtype=float)
            b = np.array([R[z] for z in coords], dtype=float)
            c = -np.linalg.solve(a, b) if coords else np.empty(0)
            h = {(0, 0): 1.0, **{z: float(v) for z, v in zip(coords, c)}}
            product = Counter()
            for (k, d), value in h.items():
                for t, x in enumerate(xs):
                    product[(t+k, x+d)] += value
            hsq = sum(v*v for v in h.values())
            gsq = sum(v*v for v in product.values())
            residual = Counter()
            for (k, d), value in h.items():
                for (r, q), count in R.items():
                    z = (k+r, d+q)
                    if z != (0, 0) and z[0] >= 0 and z[1] >= 0:
                        residual[z] += value*count
                if (k, d) != (0, 0):
                    residual[(k, d)] += value
            selected = set(coords)
            old_error = max((abs(residual[z]) for z in coords), default=0)
            require(old_error < 1e-7, "finite normal equation failed")
            outside = {z: value for z, value in residual.items() if z not in selected and value != 0}
            residual_sq = sum(v*v for v in outside.values())
            additions = sorted(outside, key=lambda z: (-abs(outside[z]), z))[:batch]
            total = hsq+gsq
            if history:
                require(total <= history[-1]["total_energy"]+1e-8, "closure increased optimum")
            history.append(dict(step=step, coordinates=len(coords), total_energy=total,
                                multiplier_energy=hsq, numerator_energy=gsq,
                                residual_sq=residual_sq,
                                lower_bound=max(2.0, total-residual_sq),
                                normal_equation_residual=old_error,
                                new_directions=[dict(time=k, value=d, derivative=outside[(k,d)]) for k,d in additions],
                                coefficients=[dict(time=k, value=d, coefficient=value) for (k,d), value in h.items()]))
            if not additions:
                break
            coords.extend(additions)
        return history


    out["complete_component_exhaustion_fits"] = {
        name: closure_fit(make(8)) for name, make in cases.items()}

    # An exact missing-coordinate witness on the complete basin source 21.
    xs = orbit(21, 8)
    R = Counter((j-i, y-x) for i, x in enumerate(xs) for j, y in enumerate(xs))
    h_exact = {(0,0): Fraction(1), (1,11): Fraction(-1,9),
               (1,1): Fraction(-1,10), (2,0): Fraction(-1,10)}
    direct = {z for z in R if z != (0,0) and z[0] >= 0 and z[1] >= 0}
    require(direct == set(h_exact)-{(0,0)}, "source 21 direct coordinates")
    for k,d in direct:
        derivative = h_exact[(k,d)] + sum(v*R[(k-j,d-e)] for (j,e),v in h_exact.items())
        require(derivative == 0, "source 21 exact normal equation")
    missing = (0,12)
    residual = sum(v*R[(missing[0]-j,missing[1]-e)] for (j,e),v in h_exact.items())
    require(residual == Fraction(-19,90), "source 21 missing-coordinate residual")
    product_exact = Counter()
    for (k, d), value in h_exact.items():
        for t, x in enumerate(xs):
            product_exact[(t+k, x+d)] += value
    energy_exact = sum(v*v for v in h_exact.values()) + sum(v*v for v in product_exact.values())
    require(energy_exact == Fraction(391,45), "source 21 exact energy")
    improved = dict(h_exact)
    improved[missing] = Fraction(19,810)
    product_improved = Counter()
    for (k, d), value in improved.items():
        for t, x in enumerate(xs):
            product_improved[(t+k, x+d)] += value
    energy_improved = sum(v*v for v in improved.values()) + sum(v*v for v in product_improved.values())
    require(energy_exact-energy_improved == Fraction(361,72900), "source 21 exact improvement")
    out["direct_coordinate_counterexample_exact"] = dict(
        seed=21, horizon=8, missing_coordinate=list(missing),
        half_derivative=str(residual), improving_coefficient=str(-residual/9),
        energy_improvement=str(residual*residual/9),
        multiplier=[dict(time=k, value=d, coefficient=str(v)) for (k,d),v in h_exact.items()])

    # An interval first test of the proposed bare entropy decrease under L.
    # Input graph (1,2,3) is linear; its transferred graph (2,1,5) is curved.
    # The curved distribution is 1+z+w with independent circle phases.
    # The two reduced one-dimensional integrands have Lipschitz constants 1,2.
    iv.dps = 35
    mesh = 256
    curved = iv.mpf(0)
    linear = iv.mpf(0)
    for j in range(mesh):
        theta = 2*iv.pi*(iv.mpf(j)+iv.mpf("0.5"))/mesh
        aa = 2+2*iv.cos(theta)
        curved += iv.log((aa+2+iv.sqrt(aa*aa+4))/2)/mesh
        linear += iv.log(1+(1+2*iv.cos(theta))**2)/mesh
    margin = curved-linear-3*iv.pi/mesh
    require(margin.a > iv.mpf("0.1"), "entropy-transfer increase not certified above one tenth")
    out["entropy_transfer_counterexample"] = dict(
        input_exponents=[1,2,3], image_exponents=[2,1,5],
        interval_precision=35, mesh=mesh,
        curved_midpoint_sum=str(curved), linear_midpoint_sum=str(linear),
        integral_difference_lower_interval=str(margin),
        error_bound="3*pi/256, from Lipschitz constants 1 and 2")

    return out
