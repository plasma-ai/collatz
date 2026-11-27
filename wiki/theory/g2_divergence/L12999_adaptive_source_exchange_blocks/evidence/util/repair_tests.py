"""Exact adaptive-basis tests; all inputs are retained corpus assets.

This tests a changed auxiliary convention, not the fixed-return-basis claim:
allow an incoming acquired original q and its native rescaling q/2 as
auxiliaries, with a multiplicatively supported affine coefficient. The
constructed output pays the complete original body, price and deadline.
No infinite-orbit assertion or source exit is made.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[6]
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
THEORY = ROOT / "wiki/theory/g2_divergence"
EV = THEORY / "L12992_paid_source_supported_exchange_paths/evidence"
sys.path.insert(0, str(EV / "util"))
import support_bank as sb


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def core(z):
    need(z != 0, "nonzero core")
    return sb.unit(z)


def valuation(p, z):
    z = abs(z)
    result = 0
    while z % p == 0:
        result += 1
        z //= p
    return result


def price(y, yp):
    ratio = yp / y
    R, S = ratio.numerator, ratio.denominator
    need(R != S, "different values")
    D = abs(R - S)
    J = (y / S) * core(R) * core(S) * core(D)
    need(J == abs(yp - y) * core(R) * core(S) / (D // core(D)),
         "complete price identity")
    A, a, B, b = y.numerator, y.denominator, yp.numerator, yp.denominator
    gnum, gden = gcd(core(A), core(B)), gcd(core(a), core(b))
    exact = core(A) * core(B) // gnum**2 * (core(a) * core(b) // gden**2)
    need(core(R) * core(S) == exact, "reduced numerator and denominator identity")
    return J


inputs = json.loads((THEORY / "L12996_recovery_lattice_closure/evidence/assets/recovery_prefixes.json").read_text())
n = inputs["source"]
need(n == 59718906902231428199135911, "unchanged source")
need(inputs["initial_payment"] == 71, "unchanged payment")
hs = sb.history(n, 149)
need(all(hs[t]["x"] > n for t in range(1,149)) and hs[149]["x"] < n,
     "actual first descent is exactly 149")
cuts = {t: sb.Cut(hs[t]) for t in range(150)}
times = inputs["cuts"]


def original(row):
    A, B = row
    need(A > 0 and gcd(A, B) == 1, "primitive original")
    return F(A * n + B, A)


q0 = original(inputs["initial"])
U0 = core(q0.numerator)
qb = F(hs[18]["x"] - hs[14]["x"]) / (cuts[18].P - cuts[14].P)
need(q0 == F(hs[60]["x"] - hs[56]["x"]) / (cuts[60].P - cuts[56].P),
     "actual return basis")


@lru_cache(None)
def unsupported(z, t, allow_initial_denominator=False):
    z = core(z)
    if allow_initial_denominator:
        while z % 11 == 0:
            z //= 11
    while (g := gcd(z, U0)) > 1:
        z //= g
    for j in range(1, t + 1):
        for i in range(j):
            while (g := gcd(z, hs[j]["x"] - hs[i]["x"])) > 1:
                z //= g
        if z == 1:
            break
    return z


def coefficient_supported(lam, t):
    return lam == 0 or (unsupported(lam.numerator, t) == 1
                        and unsupported(lam.denominator, t, True) == 1)


def edge(q, r, t, terminal):
    y, yp = cuts[t].P * q, cuts[t].P * r
    J = price(y, yp)
    ratio = r / q
    R, S = ratio.numerator, ratio.denominator
    old_lam = (r - q0) / (qb - q0)
    # A native rescaling of an acquired row replaces the fixed-return basis.
    lam = 2 * (1 - ratio)
    need(r == q + lam * (q / 2 - q), "adaptive affine identity")
    need(coefficient_supported(lam, t) == (
        unsupported(R - S, t) == 1 and unsupported(S, t, True) == 1),
        "adaptive coefficient exact support criterion")
    output = unsupported(r.numerator, t) == 1
    body = (cuts[t].body(q) and cuts[t].body(r)
            and 2 * max(y, yp) >= cuts[t].X)
    native = core(q.numerator) % core(S) == 0
    paid = (body and 4 * J < cuts[t].X and J**16 <= cuts[t].X**15
            and native and cuts[terminal].body(r))
    return dict(t=t, terminal=terminal, q_in=str(q), q_out=str(r),
                ratio=str(ratio), J=str(J), leading=[y.denominator, yp.denominator],
                terminal_leading=(cuts[terminal].P * r).denominator,
                paid=paid, output_support=output,
                fixed_coefficient_support=coefficient_supported(old_lam, t),
                fixed_coefficient_outside_numerator=unsupported(old_lam.numerator, t) if old_lam else 1,
                adaptive_coefficient=str(lam),
                adaptive_coefficient_support=coefficient_supported(lam, t),
                adaptive_auxiliary_body=cuts[t].body(q / 2),
                complete_defect_support=unsupported(R - S, t) == 1,
                native_changes=[valuation(2, R)-valuation(2, S),
                                valuation(3, R)-valuation(3, S)])


cases = []
for data in inputs["cases"]:
    prefix = []
    q = q0
    for k, (t, row) in enumerate(data["prefix"]):
        terminal = (data["prefix"][k+1][0] if k+1 < len(data["prefix"])
                    else next(u for u in times if u > t))
        r = original(row)
        e = edge(q, r, t, terminal)
        need(e["paid"], "replayed complete paid prefix")
        prefix.append(e)
        q = r
    large = max(map(original, data["old_originals"]))
    cases.append(dict(name=data["name"], prefix=prefix, tiny=q, large=large,
                      created=data["prefix"][-1][0], recoveries=[]))

Xmin = min(cuts[t].X for t in times[1:-1])
Hmax = max(2 * cuts[t].cap**2 * cuts[t].X for t in times[1:-1])
cap = isqrt((Hmax + 2 * Xmin - 1) // (2 * Xmin)) + 1
need(2 * cap**2 * Xmin >= Hmax, "complete union height bound")
triples = sb.triples(Xmin, cap)
print("complete recovery bank", len(triples), flush=True)
for case in cases:
    q = case["tiny"]
    for ti, t in enumerate(times[1:-1], 1):
        if t <= case["created"] or not cuts[t].body(q):
            continue
        y, X = cuts[t].P * q, cuts[t].X
        if 4 * y >= X:
            continue
        terminal = times[ti+1]
        for M, N, D, CS, u, v, P, Q in triples:
            if y.numerator % D:
                continue
            r = q * F(M, D)
            yp = cuts[t].P * r
            if 2 * yp < X or yp > 2 * X or not cuts[t].body(r):
                continue
            J = y * u * v
            if 4 * J >= X or J**16 > X**15 or not cuts[terminal].body(r):
                continue
            e = edge(q, r, t, terminal)
            need(e["paid"] and F(e["J"]) == J, "recovery and full price agree")
            e.update(d=D, u=u, v=v, P=P, Q=Q, old_inverse=(r == case["large"]))
            need(u * P - v * Q == D and gcd(P, Q) == 1, "modular recovery equation")
            residue = D * pow(P, -1, Q) % Q
            need((u - residue) % Q == 0, "same native-power modular progression")
            e["least_nonnegative_u"] = residue
            case["recoveries"].append(e)

summary = []
for case in cases:
    p = case["prefix"]
    rs = case["recoveries"]
    summary.append(dict(name=case["name"], recoveries=len(rs),
                        fixed_prefix=all(e["output_support"] and e["fixed_coefficient_support"] for e in p),
                        adaptive_prefix=all(e["output_support"] and e["adaptive_coefficient_support"] for e in p),
                        auxiliary_body_prefix=all(e["adaptive_auxiliary_body"] for e in p),
                        adaptive_supported_recoveries=sum(e["output_support"] and e["adaptive_coefficient_support"] for e in rs),
                        different_adaptive_supported_recoveries=sum(e["output_support"] and e["adaptive_coefficient_support"] and not e["old_inverse"] for e in rs)))
    case["tiny"], case["large"] = str(case["tiny"]), str(case["large"])
    print(summary[-1], flush=True)

# First test of the product-formula repair: all actual prefix values and all
# birth differences. The inequality carries the same unconstrained integer.
for t in range(150):
    kappa_t = F(hs[t]["x"], 1) / cuts[t].P
    e = valuation(2, kappa_t.numerator) - valuation(2, kappa_t.denominator)
    f = valuation(3, kappa_t.numerator) - valuation(3, kappa_t.denominator)
    need(kappa_t * F(2)**(-e) * F(3)**(-f) == core(hs[t]["x"]),
         "six-place product formula equals the actual state core")

for i in range(150):
    qi = F(hs[i]["x"] + 1, 1) / cuts[i].P
    for j in range(i+1, 150):
        qj = F(hs[j]["x"] + 1, 1) / cuts[j].P
        if qi == qj:
            continue
        delta = qj - qi
        need(delta > 0 and delta.denominator % 2, "plus-one monotonicity and odd denominator")
        need(delta >= F(2**i, 3**hs[j]["s"]), "product-formula lower bound")

values = sorted({F(A, a) for A in range(1, 25) for a in range(1, 17)})
count = 0
for i, y in enumerate(values):
    for yp in values[i+1:]:
        price(y, yp)
        count += 1
out = dict(summary=summary, complete_recovery_bank=len(triples), cases=cases,
           rational_identity_pairs=count, product_formula_prefixes=150)
(OUT / "repair_tests.json").write_text(json.dumps(out, indent=2) + "\n")
print("all exact checks pass", count, "rational identity pairs", flush=True)
