"""Exact joint source/norm transport at normal cuts."""

from fractions import Fraction as F
from math import gcd, lcm, log2
import integral as ac
from common import require
import norms

cs = ac.cs


def lg(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)


def gauss_basis(T):
    u, v = ((1, 0), (0, 1))
    x, y = (cs.apply(T, u), cs.apply(T, v))
    for _ in range(10000):
        if cs.dot(y, y) < cs.dot(x, x):
            u, v, x, y = (v, u, y, x)
        k = cs.combine.near(cs.dot(x, y), cs.dot(x, x))
        if not k:
            break
        v, y = (cs.add(v, u, -k), cs.add(y, x, -k))
    else:
        raise AssertionError("Gauss iteration ceiling")
    require(abs(cs.combine.det(u, v)) == 1, "abs(cs.combine.det(u, v)) == 1")
    if not u[0] & 1:
        u, v = (v, u)
    require(u[0] & 1, "u[0] & 1")
    if v[0] & 1:
        v = cs.add(v, u, -1)
    require(not v[0] & 1, "not v[0] & 1")
    require(abs(cs.combine.det(u, v)) == 1, "abs(cs.combine.det(u, v)) == 1")
    return (u, v)


def precompose(T, columns):
    return [(cs.dot(row, columns[0]), cs.dot(row, columns[1])) for row in T]


def norm(T, z):
    return cs.l1(cs.apply(T, z))


def operator(oldT, newT):
    """Exact max newnorm(z)/oldnorm(z), by all old polygon vertices."""
    best, arg = (F(0), None)
    for a, b in oldT:
        if not (a or b):
            continue
        z = (b, -a)
        value = F(norm(newT, z), norm(oldT, z))
        if value > best:
            best, arg = (value, z)
    require(best > 0, "best > 0")
    return (best, arg)


def gram_certificate(old, new, exact_cost):
    """C <= 2^-k from an exact two-by-two positive-semidefinite comparison."""

    def gram(T):
        return (
            sum((a * a for a, b in T)),
            sum((a * b for a, b in T)),
            sum((b * b for a, b in T)),
        )

    A, B = (gram(old["chartT"]), gram(new["chartT"]))
    m = len(new["chartT"])

    def holds(k):
        factor = F(2) ** (2 * k) * m * F(old["denom"], new["denom"]) ** 2
        u, v, w = [aa - factor * bb for aa, bb in zip(A, B)]
        return u >= 0 and w >= 0 and (u * w - v * v >= 0)

    k = -ac.floorlog(exact_cost)
    while not holds(k):
        k -= 1
    while holds(k + 1):
        k += 1
    require(exact_cost <= F(2) ** (-k), "exact_cost <= F(2) ** (-k)")
    return k


def setup(kind, N):
    S = norms.setup(kind, N)
    if not S["normal"]:
        return None
    rho = S["src"] % (1 << S["H"])
    prefix_rho = (
        -1
        - sum(
            (c * 2**j * pow(3**j, -1, 1 << S["H"]) for j, c in S["f"].items() if j <= N)
        )
    ) % (1 << S["H"])
    require(prefix_rho == rho, "prefix_rho == rho")
    T = [(a - rho * b, (1 << S["H"]) * b) for a, b in S["T"]]
    U = gauss_basis(T)
    chart = precompose(T, U)
    (raw1, z1), _ = ac.minimum(T, odd_first=True)
    (raw2, z2), _ = ac.minimum(T, excluded=z1, odd_first=True)
    denom = S["scale"] * (1 << S["H"])
    S.update(
        rho=rho,
        latticeT=T,
        chartT=chart,
        U=U,
        denom=denom,
        pair_gain=F(denom, raw2),
        first_gain=F(denom, raw1),
        coeffs=(z1, z2),
    )
    for z in (z1, z2):
        a, b = (z[0], (1 << S["H"]) * z[1] - rho * z[0])
        require(a & 1 and gcd(a, b) == 1, "a & 1 and gcd(a, b) == 1")
        require(
            (a * S["src"] + b) % (1 << S["H"]) == 0,
            "(a * S['src'] + b) % (1 << S['H']) == 0",
        )
    S["first_is_actual_root"] = (
        S["M"] is not None and z1[0] * (S["M"] - rho) + (1 << S["H"]) * z1[1] == 0
    )
    return S


def full_lift_checks(S):
    """Reconstruct the unique integral lifts and divide their complete content."""
    rows = cs.module(S["f"], S["N"])
    n = S["n"]
    weights = [2**i * 3 ** (n - i) for i in range(n + 1)]
    images = []
    for P, B in rows:
        a = cs.dot([int(P[i]) for i in range(n + 1)], weights)
        b = a + cs.dot([int(B[i]) for i in range(n + 1)], weights)
        images.append((a, b))
    determinant = cs.combine.det(*images)
    checks = []
    for coeff in S["coeffs"]:
        z = (coeff[0], (1 << S["H"]) * coeff[1] - S["rho"] * coeff[0])
        alpha = F(cs.combine.det(z, images[1]), determinant)
        beta = F(cs.combine.det(images[0], z), determinant)
        P = [
            alpha * int(rows[0][0][i]) + beta * int(rows[1][0][i]) for i in range(n + 1)
        ]
        L = lcm(*(p.denominator for p in P))
        pp = [int(L * p) for p in P]
        bp = [
            sum((pp[i] * S["f"].get(k - i, 0) for i in range(k + 1)))
            for k in range(n + 1)
        ]
        a = cs.dot(pp, weights)
        b = a + cs.dot(bp, weights)
        require(
            (a, b) == cs.scale(z, L) and gcd(a, b) == L,
            "(a, b) == cs.scale(z, L) and gcd(a, b) == L",
        )
        cost = F(cs.dot([abs(p) for p in pp], weights), L)
        require(
            cost == F(norm(S["latticeT"], coeff), S["scale"]),
            "cost == F(norm(S['latticeT'], coeff), S['scale'])",
        )
        value = z[0] * S["src"] + z[1]
        valuation = (
            None
            if value == 0 and S["M"] is not None
            else cs.forms.v2(value % (1 << S["prec"]))
        )
        require(
            valuation is None or S["H"] <= valuation < S["prec"],
            "valuation is None or S['H'] <= valuation < S['prec']",
        )
        checks.append(
            dict(
                content_bits=L.bit_length(),
                content_two=cs.forms.v2(L),
                actual_value_v2=valuation,
                root_sign=-((z[0] > 0) - (z[0] < 0)) * ((z[1] > 0) - (z[1] < 0)),
                pair_hex=[hex(zi) for zi in z],
            )
        )
    return checks


def adjacent_identity(old, new):
    """Unique exact correction between adjacent normal cuts."""
    require(
        new["n"] == old["n"] + 1 and new["N"] == old["N"] + 2,
        "new['n'] == old['n'] + 1 and new['N'] == old['N'] + 2",
    )
    n, N, f = (old["n"], old["N"], new["f"])
    oldrows = cs.module(f, N)
    middle = cs.module(f, N + 1)
    row = next((r for r in middle if cs.degree(r) == n))

    def discrepancy(r, k):
        P, B = r
        return sum(
            (int(P[k - j]) * c for j, c in f.items() if 0 <= k - j <= P.degree())
        ) - int(B[k])

    e = discrepancy(row, N + 1)
    require(e != 0, "e != 0")
    weight = [2**i * 3 ** (n + 1 - i) for i in range(n + 2)]
    correction = [
        3 * int(row[0][i - 1]) - 2 * int(row[0][i]) if i else -2 * int(row[0][0])
        for i in range(n + 2)
    ]
    corrD = cs.dot(weight, [abs(c) for c in correction])
    charges = []
    for P, B in oldrows:
        e0 = discrepancy((P, B), N)
        Pnew = [F(int(P[i - 1]), 2) if i else F(0) for i in range(n + 2)]
        Pnew = [v + F(e0, 4 * e) * c for v, c in zip(Pnew, correction)]
        Bnew = [
            sum((Pnew[i] * f.get(k - i, 0) for i in range(k + 1))) for k in range(n + 2)
        ]
        for k in range(n + 2, N + 2):
            require(
                sum((Pnew[i] * f.get(k - i, 0) for i in range(n + 2))) == 0,
                "sum((Pnew[i] * f.get(k - i, 0) for i in range(n + 2))) == 0",
            )
        a = cs.dot(Pnew, weight)
        b = a + cs.dot(Bnew, weight)
        oldweight = [2**i * 3 ** (n - i) for i in range(n + 1)]
        olda = cs.dot([int(P[i]) for i in range(n + 1)], oldweight)
        oldb = olda + cs.dot([int(B[i]) for i in range(n + 1)], oldweight)
        require((a, b) == (olda, oldb), "(a, b) == (olda, oldb)")
        D = cs.dot([abs(int(P[i])) for i in range(n + 1)], oldweight)
        Dnew = cs.dot([abs(x) for x in Pnew], weight)
        charge = D + F(abs(e0) * corrD, 4 * abs(e))
        require(Dnew <= charge, "Dnew <= charge")
        charges.append(lg(charge / D))
    R, arg = operator(old["T"], new["T"])
    R *= F(old["scale"], new["scale"])
    return dict(
        log_same_image_cost=lg(R),
        log_row_charge=charges,
        discrepancy_bits=abs(e).bit_length(),
    )


def comparison(old, new):
    factor = F(old["denom"], new["denom"])
    raw, _ = operator(old["latticeT"], new["latticeT"])
    reduced, witness = operator(old["chartT"], new["chartT"])
    raw *= factor
    reduced *= factor
    require(
        new["pair_gain"] * reduced >= old["pair_gain"],
        "new['pair_gain'] * reduced >= old['pair_gain']",
    )
    out = dict(
        oldN=old["N"],
        newN=new["N"],
        delta_H=new["H"] - old["H"],
        log_raw_cost=lg(raw),
        log_reduced_cost=lg(reduced),
        reduced_cost_floor_log=ac.floorlog(reduced),
        contracts=reduced < 1,
        gram_contraction_bits=gram_certificate(old, new, reduced),
        pair_gain_drops=new["pair_gain"] < old["pair_gain"],
        log_any_chart_cost_lower=lg(old["pair_gain"] / new["pair_gain"]),
        old_pair_gain=lg(old["pair_gain"]),
        new_pair_gain=lg(new["pair_gain"]),
        parity_ok=True,
    )
    if new["n"] == old["n"] + 1:
        out.update(adjacent_identity(old, new))
    return out


def run(kind, Ns):
    cuts = [S for N in Ns if (S := setup(kind, N)) is not None]
    require(len(cuts) >= 2, "len(cuts) >= 2")
    rows = [comparison(old, new) for old, new in zip(cuts, cuts[1:])]
    endpoint = comparison(cuts[0], cuts[-1])
    product = F(1)
    for old, new in zip(cuts, cuts[1:]):
        product *= operator(old["chartT"], new["chartT"])[0] * F(
            old["denom"], new["denom"]
        )
    endcost = operator(cuts[0]["chartT"], cuts[-1]["chartT"])[0] * F(
        cuts[0]["denom"], cuts[-1]["denom"]
    )
    require(endcost <= product, "endcost <= product")
    return dict(
        kind=kind,
        cuts=[S["N"] for S in cuts],
        rows=rows,
        endpoint=endpoint,
        sum_log_raw_cost=sum((r["log_raw_cost"] for r in rows)),
        sum_log_reduced_cost=sum((r["log_reduced_cost"] for r in rows)),
        product_reduced_cost_floor_log=ac.floorlog(product),
        pair_gain_start=lg(cuts[0]["pair_gain"]),
        pair_gain_end=lg(cuts[-1]["pair_gain"]),
        root_at_start=cuts[0]["first_is_actual_root"],
        root_at_end=cuts[-1]["first_is_actual_root"],
        endpoint_reduced_cost_hex=[
            hex(x)
            for x in (
                operator(cuts[0]["chartT"], cuts[-1]["chartT"])[0]
                * F(cuts[0]["denom"], cuts[-1]["denom"])
            ).as_integer_ratio()
        ],
        endpoint_charts=[
            [[hex(x) for x in col] for col in S["U"]] for S in (cuts[0], cuts[-1])
        ],
        endpoint_lifts=[full_lift_checks(S) for S in (cuts[0], cuts[-1])],
        adjacent_checks=sum(("log_same_image_cost" in r for r in rows)),
    )
