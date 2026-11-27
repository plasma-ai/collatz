"""Full-cone Gram corrections, scalar recursion, and paid deficit matrices."""

from collections import defaultdict
from fractions import Fraction as Q
from math import comb
import time
import polynomials as ex
from polynomials import require
from moment_arithmetic import zero_time_weight


def positive(r):
    return r[0] > 0 or (r[0] == 0 and r[1] > 1)


def fit(n, N, a=3, c=1, switching=False, mode="profiles", level=1):
    started = time.monotonic()
    xs = ex.orbit(n, a, c, N)
    B = {
        (t, Q((a - 2) * x + c if not switching or x % 2 else (a - 2) * x)): 1
        for t, x in enumerate(xs)
    }
    q = {(0, Q(1)): 1, (1, Q(a, 2)): -1}
    if switching:
        q = ex.mul(q, {(0, Q(1)): 1, (1, Q(1, 2)): -1})
    g = ex.mul(q, B)
    e = ex.norm(q) + ex.norm(g)
    P = ex.positive_weight([q, g])
    lam = zero_time_weight([q, g])
    require(lam[Q(1)] == e, "lam[Q(1)] == e")
    P.update({(0, r): v for r, v in lam.items() if r > 1})
    require(all((positive(k) for k in P)), "all((positive(k) for k in P))")
    if mode == "powers":
        directions = []
        power = {(0, Q(1)): 1}
        for _ in range(level):
            power = ex.mul(power, P)
            directions.append(power)
    else:
        grouped = defaultdict(dict)
        for key, coefficient in P.items():
            grouped[key[0]][key] = coefficient
        directions = [grouped[d] for d in sorted(grouped)]
        if mode == "split_zero":
            directions = [grouped[d] for d in sorted(grouped) if d]
            directions += [
                {key: coefficient} for key, coefficient in grouped[0].items()
            ]
        elif mode == "mixed":
            directions += [
                ex.mul(directions[i], directions[j])
                for i in range(len(directions))
                for j in range(i + 1)
            ]
            directions = ex.independent_columns(directions)
        elif mode != "profiles":
            raise ValueError(mode)
    hc = [ex.mul(q, p) for p in directions]
    gc = [ex.mul(g, p) for p in directions]
    H, _ = ex.gram(hc)
    G, rows = ex.gram(gc)
    for i in range(len(G)):
        for j in range(len(G)):
            G[i][j] += H[i][j]
    b = [ex.inner(q, hh) + ex.inner(g, gg) for hh, gg in zip(hc, gc)]
    alpha = ex.solve_bareiss(G, b)
    energy = Q(e) - sum((x * y for x, y in zip(b, alpha)))
    h = defaultdict(Q, q)
    for coefficient, col in zip(alpha, hc):
        for key, value in col.items():
            h[key] -= coefficient * value
    h = {key: value for key, value in h.items() if value}
    require(h[0, Q(1)] == 1, "h[0, Q(1)] == 1")
    require(
        all((positive(key) for key in h if key != (0, Q(1)))),
        "all((positive(key) for key in h if key != (0, Q(1))))",
    )
    hn = ex.norm(h)
    require(1 <= hn <= energy <= e, "1 <= hn <= energy <= e")
    direct = N <= 28
    if direct:
        require(
            ex.norm(ex.mul(h, B)) + hn == energy, "ex.norm(ex.mul(h, B)) + hn == energy"
        )
    row = {
        "n": n,
        "N": N,
        "a": a,
        "c": c,
        "switching": switching,
        "mode": mode,
        "level": level,
        "columns": len(directions),
        "seed_energy": e,
        "energy": ex.summary(energy),
        "h_norm": ex.summary(hn),
        "h_time_zero_terms": sum((t == 0 for t, _ in h)),
        "h_terms": len(h),
        "complete_product_rows": rows,
        "direct_product_checked": direct,
        "normalization": "constant monomial 1; other monomials in positive cone",
        "elapsed_seconds": time.monotonic() - started,
    }
    return row


def recursion(n, N, levels=2):
    xs = ex.orbit(n, N=N)
    B = {(t, Q(x + 1)): 1 for t, x in enumerate(xs)}
    q = {(0, Q(1)): 1, (1, Q(3, 2)): -1}
    g = ex.mul(q, B)
    out = []
    for k in range(levels):
        started = time.monotonic()
        e = ex.norm(q) + ex.norm(g)
        P = ex.positive_weight([q, g])
        lam = zero_time_weight([q, g])
        require(lam[Q(1)] == e, "lam[Q(1)] == e")
        P.update({(0, r): v for r, v in lam.items() if r > 1})
        require(all((positive(key) for key in P)), "all((positive(key) for key in P))")
        variance_half = ex.norm(P)
        qp, gp = (ex.mul(q, P), ex.mul(g, P))
        cubic = ex.norm(qp) + ex.norm(gp)
        require(
            ex.inner(q, qp) + ex.inner(g, gp) == variance_half,
            "ex.inner(q, qp) + ex.inner(g, gp) == variance_half",
        )
        alpha = Q(variance_half) / cubic
        qnew, gnew = (defaultdict(Q, q), defaultdict(Q, g))
        for key, value in qp.items():
            qnew[key] -= alpha * value
        for key, value in gp.items():
            gnew[key] -= alpha * value
        q = {key: value for key, value in qnew.items() if value}
        g = {key: value for key, value in gnew.items() if value}
        predicted = e - Q(variance_half * variance_half) / cubic
        require(
            ex.norm(q) + ex.norm(g) == predicted, "ex.norm(q) + ex.norm(g) == predicted"
        )
        require(ex.mul(q, B) == g, "ex.mul(q, B) == g")
        require(q[0, Q(1)] == 1, "q[0, Q(1)] == 1")
        require(
            all((positive(key) for key in q if key != (0, Q(1)))),
            "all((positive(key) for key in q if key != (0, Q(1))))",
        )
        row = {
            "n": n,
            "N": N,
            "iteration": k + 1,
            "energy_before": ex.summary(e),
            "energy_after": ex.summary(predicted),
            "h_norm": ex.summary(ex.norm(q)),
            "P_terms": len(P),
            "h_terms": len(q),
            "g_terms": len(g),
            "alpha": str(alpha),
            "elapsed_seconds": time.monotonic() - started,
        }
        out.append(row)
    return out


def resolvent(n, N, a=3, c=1, levels=2):
    started = time.monotonic()
    xs = ex.orbit(n, a, c, N)
    B = {(t, Q((a - 2) * x + c)): 1 for t, x in enumerate(xs)}
    q = {(0, Q(1)): 1, (1, Q(a, 2)): -1}
    g = ex.mul(q, B)
    e = ex.norm(q) + ex.norm(g)
    P = ex.positive_weight([q, g])
    P.update({(0, r): v for r, v in zero_time_weight([q, g]).items() if r > 1})
    denominator = dict(P)
    denominator[0, Q(1)] = e
    moment, sizes, power = ([], [], P)
    for j in range(2 * levels):
        moment.append(ex.norm(power))
        sizes.append(len(power))
        if j + 1 < 2 * levels:
            power = ex.mul(power, denominator)
    answers = []
    previous = Q(0)
    for k in range(1, levels + 1):
        M = [[moment[i + j + 1] for j in range(k)] for i in range(k)]
        b = moment[:k]
        alpha = ex.solve_bareiss(M, b)
        lower = sum((x * y for x, y in zip(b, alpha)))
        require(previous <= lower < 1, "previous <= lower < 1")
        previous = lower
        upper = e * (1 - lower)
        answers.append(
            {
                "level": k,
                "deficit_lower": ex.summary(lower),
                "complete_energy_upper": ex.summary(upper),
                "coefficients": [str(x) for x in alpha],
            }
        )
    row = {
        "n": n,
        "N": N,
        "a": a,
        "c": c,
        "seed_energy": e,
        "weighted_moments": moment,
        "support_sizes": sizes,
        "bounds": answers,
        "elapsed_seconds": time.monotonic() - started,
    }
    return row


def finite_approx(n, N, a=3, c=1, switching=False):
    xs = ex.orbit(n, a, c, N)
    B = {
        (t, Q((a - 2) * x + c if not switching or x % 2 else (a - 2) * x)): 1
        for t, x in enumerate(xs)
    }
    q = {(0, Q(1)): 1, (1, Q(a, 2)): -1}
    if switching:
        q = ex.mul(q, {(0, Q(1)): 1, (1, Q(1, 2)): -1})
    g = ex.mul(q, B)
    e = ex.norm(q) + ex.norm(g)
    P = ex.positive_weight([q, g])
    P.update({(0, r): v for r, v in zero_time_weight([q, g]).items() if r > 1})
    require(all((positive(key) for key in P)), "all((positive(key) for key in P))")
    P2 = ex.mul(P, P)
    variance_half = ex.norm(P)
    Z = defaultdict(int, P2)
    for key, coefficient in P.items():
        Z[key] += e * coefficient
    K = ex.norm(Z)
    H_energy_upper = e - Q(e * variance_half * variance_half, K)
    L = e + sum((abs(v) for v in P.values()))
    C = Q(2 * L * L, e)
    r = 1 - Q(e) / C
    degree = 2
    beta = 1 - r ** (degree + 1)
    coefficients = [
        Q(e)
        / C
        / beta
        * (-1 / C) ** j
        * sum((Q(comb(k, j)) * r ** (k - j) for k in range(j, degree + 1)))
        for j in range(degree + 1)
    ]
    require(coefficients[0] == 1, "coefficients[0] == 1")
    h = defaultdict(Q)
    for coefficient, power in zip(coefficients, [{(0, Q(1)): 1}, P, P2]):
        for key, value in ex.mul(q, power).items():
            h[key] += coefficient * value
    h = {key: v for key, v in h.items() if v}
    require(
        h[0, Q(1)] == 1 and all((positive(key) for key in h if key != (0, Q(1)))),
        "h[0, Q(1)] == 1 and all((positive(key) for key in h if key != (0, Q(1))))",
    )
    E2 = ex.norm(h) + ex.norm(ex.mul(h, B))
    row = {
        "n": n,
        "N": N,
        "a": a,
        "c": c,
        "switching": switching,
        "e": e,
        "B": variance_half,
        "K": K,
        "L": L,
        "rational_H_energy_upper": ex.summary(H_energy_upper),
        "normalized_degree_two_energy": ex.summary(E2),
        "C": str(C),
        "eta_squared": str(1 - Q(e * e, 4 * L * L)),
        "beta": str(beta),
        "constant_monomial": "1",
    }
    return row
