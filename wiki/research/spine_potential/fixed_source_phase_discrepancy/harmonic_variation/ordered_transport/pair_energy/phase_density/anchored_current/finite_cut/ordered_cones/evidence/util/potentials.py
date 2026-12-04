"""Native graph potentials, paid first deviation, and sharp mixture tests.

The ordinary source is fixed within each finite fixture. Increasing a fixture
length changes its CRT source and supplies no hypothetical infinite example.
"""

from fractions import Fraction as F
from math import isqrt

from .checks import check
from .cycles import dbinary, graph, native_source, orbit, vp


def value(start, policy, r, P):
    path = []
    seen = {}
    v = start
    while v not in seen:
        seen[v] = len(path)
        path.append(v)
        v = policy[v]
    a = seen[v]
    b = len(path) - a
    cyc = sum((r**j * F(path[a + j][0], P) for j in range(b))) / (1 - r**b)
    return sum((r**j * F(path[j][0], P) for j in range(a))) + r**a * cyc


def optimal(adj, P, Q):
    r = F(Q, P)
    policy = {v: ws[0] for v, ws in adj.items()}
    for it in range(1000):
        vals = {v: value(v, policy, r, P) for v in adj}
        new = {v: min(ws, key=lambda w: vals[w]) for v, ws in adj.items()}
        if new == policy:
            slack = {
                (v, w): F(v[0], P) + r * vals[w] - vals[v]
                for v, ws in adj.items()
                for w in ws
            }
            check(all((s >= 0 for s in slack.values())), "Bellman inequalities")
            check(
                all(
                    (
                        slack[v, w] > 0
                        for v, ws in adj.items()
                        for w in ws
                        if w != policy[v]
                    )
                ),
                "strict alternative branches",
            )
            return (policy, vals, slack, it + 1)
        check(any((new[v] != policy[v] for v in adj)), "strict policy progress")
        policy = new
    raise RuntimeError("Policy iteration cap")


def ceil(x):
    return -(-x.numerator // x.denominator)


def fixture(P, Q, cs, M, kind):
    r = F(Q, P)
    bits = dbinary(M + 1) if kind == "full" else [j.bit_count() % 2 for j in range(64)]
    h = len(bits)
    tape = [cs[bits[j % h]] for j in range(2 * h + M + 1)]
    m = native_source(P, Q, tape)
    words = {
        9: {5: "110", 7: "101"},
        243: {251: "1110110", 287: "1101110"},
        2187: {2363: "11110111000", 2491: "11110110100"},
    }[P]
    guard = "".join((words[c] for c in tape))
    xo = orbit(m, len(guard))
    check("".join((str(x & 1) for x in xo[:-1])) == guard, "native internal guards")
    xs = [m]
    B = 0
    for j, c in enumerate(tape):
        check((P * xs[-1] + c) % Q == 0, "native integrality")
        xs.append((P * xs[-1] + c) // Q)
        if j < h:
            B = P * B + Q**j * c
    reps, adj = graph(tape, M, h)
    check(all((w in adj for ws in adj.values() for w in ws)), "no graph sinks")
    policy, vals, slack, it = optimal(adj, P, Q)
    start = tuple(tape[h : h + M])
    gamma = vals[start]
    delta = min((v for v in slack.values() if v > 0))
    v = start
    path = []
    while len(adj[v]) == 1:
        check(v not in path, "deterministic closed component")
        path.append(v)
        v = policy[v]
    j = len(path)
    other = next((w for w in adj[v] if w != policy[v]))
    alt = (
        sum((r**k * F(w[0], P) for k, w in enumerate(path + [v])))
        + r ** (j + 1) * vals[other]
    )
    check(alt > gamma, "alternative above optimum")
    R = (M + j) * (Q.bit_length() - 1) + vp(cs[1] - cs[0], 2)
    diff = alt - gamma
    check(
        vp(diff.numerator, 2) - vp(diff.denominator, 2) == R,
        "sharp determinant precision",
    )
    for pole in (gamma, alt):
        check(pole.denominator % 2 == 1, "odd pole denominator")
        check(
            (pole.denominator * xs[h] + pole.numerator) % 2**R == 0,
            "actual source phase",
        )
    vv = [tuple(tape[h + k : h + k + M]) for k in range(h + 1)]
    ss = [slack[vv[k], vv[k + 1]] for k in range(h)]
    L = next((k for k, s in enumerate(ss) if s > 0))
    finite = sum((r**k * F(tape[h + k], P) for k in range(h))) + r**h * vals[vv[h]]
    paid = sum((r**k * s for k, s in enumerate(ss)))
    check(finite - gamma == paid and paid >= delta * r**L, "finite slack telescope")
    W = gamma.denominator * xs[h] + gamma.numerator
    check(W > 0 and W % Q**L == 0 and (Q**L <= W), "paid first deviation")
    check(P**2 < Q**3 and r ** (2 * L) * W >= 1, "square-root gap")
    root = isqrt(W) + 1
    K = max(1, ceil(2 * diff * root / delta))
    K += 1 - K % 2
    shrunk = gamma + diff / K
    check(gamma < shrunk < finite, "strict real-price repair")
    check(
        vp((shrunk - gamma).numerator, 2) - vp((shrunk - gamma).denominator, 2) == R,
        "odd mixing preserves sharp precision",
    )
    Jlo = F(P**h * m + B, P**h) + r**h * gamma
    Jhi = F(P**h * m + B, P**h) + r**h * shrunk
    D = 2**R * Q**h
    width = D * (1 / Jlo - 1 / Jhi)
    return {
        "P": P,
        "Q": Q,
        "M": M,
        "kind": kind,
        "h": h,
        "m": m,
        "source_varies_between_fixtures": True,
        "vertices": len(adj),
        "policy_iterations": it,
        "minimum_pole": str(gamma),
        "alternative_pole": str(alt),
        "sharp_binary_precision": R,
        "first_nonoptimal_edge": L,
        "source_pole_value": W,
        "minimum_slack": str(delta),
        "finite_paid_gap": str(paid),
        "odd_shrink": K,
        "coefficient_interval_width": str(width),
    }
