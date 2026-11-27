"""All-rotation sorting and legal reflected-profile repairs.

Input is the freshly computed source list, never an output JSON file."""

from __future__ import annotations

from fractions import Fraction

from .core import require as need


def rho(e, g):
    R = B = 0
    for a in e:
        R = g * R + 2**B
        B += a
    return R


def heights(e, f):
    H = [0]
    for a, b in zip(e, f):
        H.append(H[-1] + b - a)
    need(H[-1] == 0, "same sums")
    return H[:-1]


def word(e, H):
    return tuple(a + H[(i + 1) % len(H)] - H[i] for i, a in enumerate(e))


def test(z):
    e = tuple(z["source"])
    K = len(e)
    D = z["delta"]
    G = z["G"]
    g = z["multiplier"]
    c = z["forcing"]
    H = [heights(e, e[r:] + e[:r]) for r in range(K)]
    Q = [tuple(sorted(H[r][i] for r in range(K))) for i in range(K)]
    ranks = [tuple(Q[i][j] for i in range(K)) for j in range(K)]
    fs = [word(e, h) for h in ranks]
    R = rho(e, g)
    Ns = [rho(f, g) for f in fs]
    need(all(min(f) >= 1 and sum(f) == sum(e) for f in fs), "rank legality")
    need(
        sum(Ns) == sum(rho(e[r:] + e[:r], g) for r in range(K)),
        "sorted exponential sum",
    )
    need(sum(Ns) % G == 0, "sum full gcd")
    records = []
    for j, (f, N) in enumerate(zip(fs, Ns)):
        if N < R or N % G:
            records.append(
                dict(
                    rank=j,
                    target=list(f),
                    height=list(ranks[j]),
                    rho=N,
                    value=str(Fraction(c * N, D)),
                    residue=N % G,
                    negative=N < R,
                    admitted=N % G == 0,
                )
            )
    # Repair outside the lattice: reflect a rotation profile where literal
    # exponent positivity survives, then sort reflected and ordinary profiles.
    reflect = [
        tuple(-v for v in h) for h in H if min(word(e, tuple(-v for v in h))) >= 1
    ]
    rfs = [word(e, h) for h in reflect]
    pool = H + reflect
    P = [tuple(sorted(pool[r][i] for r in range(len(pool)))) for i in range(K)]
    F = [word(e, tuple(P[i][j] for i in range(K))) for j in range(len(pool))]
    allrep = set(rfs + F)
    rep = []
    for f in sorted(allrep):
        need(min(f) >= 1 and sum(f) == sum(e), "repair legality")
        N = rho(f, g)
        if N < R:
            rep.append(
                dict(
                    target=list(f),
                    rho=N,
                    value=str(Fraction(c * N, D)),
                    residue=N % G,
                    admitted=N % G == 0,
                )
            )
    return dict(
        name=z["name"],
        all_profiles_nonnegative=all(min(h) >= 0 for h in H),
        rank_targets=len(set(fs)),
        rank_negative=sum(N < R for N in Ns),
        rank_admitted_negative=sum(N < R and N % G == 0 for N in Ns),
        rank_nonzero_residues=sum(N % G != 0 for N in Ns),
        rank_records=records,
        legal_reflections=len(reflect),
        repair_unique=len(allrep),
        repair_negative=len(rep),
        repair_admitted_negative=sum(r["admitted"] for r in rep),
        repair_records=rep,
    )


def run(uncrossing):
    return dict(results=[test(row) for row in uncrossing["results"]])
