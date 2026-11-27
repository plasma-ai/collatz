"""Exact first tests of rank, deep heads, and complete corrections.

The families vary the source and make no infinite-orbit claim. Each energy
uses one fixed source and includes both full polynomial products.
"""
from collections import defaultdict
from fractions import Fraction as Q
import json
from pathlib import Path

from sympy import factorint


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def v2(x):
    require(x > 0, "positive shifted domain")
    return (x & -x).bit_length() - 1


def orbit(n, a, c, N):
    xs = [n]
    for _ in range(N):
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return xs


def clean(p):
    return {m: z for m, z in p.items() if z}


def mul(p, q):
    out = defaultdict(Q)
    for (t, r), z in p.items():
        for (u, s), w in q.items():
            out[t + u, r * s] += z * w
    return clean(out)


def norm(p):
    return sum((z * z for z in p.values()), Q(0))


def corr(p):
    out = defaultdict(Q)
    for (t, r), z in p.items():
        for (u, s), w in p.items():
            out[t - u, r / s] += z * w
    return clean(out)


def complete_trial(n, N, a=3, c=1):
    xs = orbit(n, a, c, N)
    vs = [(a - 2) * x + c for x in xs]
    require(min(vs) > 0, "nonzero character arguments")
    Z = {(t, Q(v)): Q(1) for t, v in enumerate(vs[:-1])}
    A = {(0, Q(1)): Q(1), (1, Q(a, 2)): Q(-1)}
    R = mul(A, Z)
    starts = [0] + [t + 1 for t in range(N - 1) if xs[t] % 2 == 0]
    require(norm(A) + norm(R) == 2 + 2 * len(starts), "complete seed energy")
    P = defaultdict(Q)
    for part in (corr(A), corr(R)):
        for m, z in part.items():
            if m[0] > 0:
                P[m] += z
    P = clean(P)
    rho = norm(P)
    gamma = norm(mul(A, P)) + norm(mul(R, P))
    alpha = rho / gamma
    k = {m: -alpha * z for m, z in P.items()}
    k[0, Q(1)] = Q(1)
    h = mul(A, k)
    product = mul(R, k)
    require(product == mul(h, Z), "full product equality")
    energy = norm(h) + norm(product)
    require(energy == 2 + 2 * len(starts) - rho * rho / gamma, "exact saving")
    require(h.get((0, Q(1))) == 1, "normalization")
    require(all(t > 0 or (t, r) == (0, 1) for t, r in h), "zero row one")
    return dict(n=str(n), N=N, B=len(starts), P_terms=len(P),
                alpha=str(alpha), energy=str(energy), multiplier_norm=str(norm(h)),
                product_norm=str(norm(product)), terminal_time=max(t for t, _ in product))


class Rank:
    def __init__(self):
        self.basis = {}

    def add(self, vector):
        row = {p: Q(e) for p, e in vector.items() if e}
        for p in sorted(self.basis):
            if p in row:
                q = row[p]
                for f, e in self.basis[p].items():
                    row[f] = row.get(f, Q(0)) - q * e
                    if row[f] == 0:
                        del row[f]
        if not row:
            return False
        p = min(row)
        q = row[p]
        self.basis[p] = {f: e / q for f, e in row.items()}
        return True


def rank_census(n, N=120):
    xs = orbit(n, 3, 1, N)
    starts = [0] + [t + 1 for t in range(N - 1) if xs[t] % 2 == 0]
    rank = Rank()
    rank.add({2: 1})
    rank.add({3: 1})
    primes = {2, 3}
    witnesses = []
    for t in starts:
        v = xs[t] + 1
        fac = {int(p): int(e) for p, e in factorint(v).items()}
        before = len(rank.basis)
        grew = rank.add(fac)
        if grew and set(fac) <= primes:
            witnesses.append(dict(time=t, head=v, previous_rank=before, factors=fac))
        primes.update(fac)
    return dict(n=n, B=len(starts), rank=len(rank.basis),
                rank_growth_without_new_prime=witnesses)


def deep_family(D):
    require(D >= 3 and D % 2 == 1, "family domain")
    n = (2 ** (D + 2) - 5) // 3
    xs = orbit(n, 3, 1, D + 5)
    vs = [x + 1 for x in xs]
    require(vs[0] == 2 * (2 ** (D + 1) - 1) // 3, "first head")
    require(v2(vs[0]) == 1 and vs[2] == 2**D, "dependent deep head")
    require(vs[D + 3] == (3**D + 1) // 2, "complete deep return")
    require(v2(vs[D + 3]) == 1, "following length two")
    rank = Rank()
    rank.add({2: 1})
    rank.add({3: 1})
    rank.add({int(p): int(e) for p, e in factorint(vs[0]).items()})
    before = len(rank.basis)
    grew = rank.add({2: D})
    require(before == 3 and not grew, "exact absolute rank deficit")
    # Joint eta,w independence: the first head has an outside prime,
    # which occurs in eta=s^2 chi(2^D/v_0), but not in w=s chi(3/2).
    fac0 = factorint(vs[0])
    require(any(p not in (2, 3) for p in fac0), "relative head independent")
    for k, y in enumerate(vs[2:]):
        require((2**k) * y <= (3**k) * (2**D), "height pd certificate prefix")
    return dict(D=D, n=n, heads=[vs[0], vs[2], vs[D + 3]],
                absolute_rank_first_two=before, second_relative_head_order="infinite",
                complete_trials=[complete_trial(n, N) for N in (2, D + 3, D + 5)])


def smooth_preheads(D):
    # Lift 3*5^k+1=0 mod 2^(D+1), and force exact valuation D+1.
    m = D + 1
    k = 0
    for j in range(3, m + 1):
        if (3 * pow(5, k, 2**j) + 1) % (2**j):
            k += 2 ** (j - 3)
    if (3 * pow(5, k, 2 ** (m + 1)) + 1) % (2 ** (m + 1)) == 0:
        k += 2 ** (m - 2)
    k += 2 ** (D + 1)
    u = 5**k
    require(v2(3 * u + 1) == D + 1, "exact lifted depth")
    n = 2 * u - 1
    xs = orbit(n, 3, 1, 2)
    require(v2(xs[-1] + 1) == D, "actual post-even head depth")
    require(xs[-1] + 1 == (3 * u + 1) // 2, "unit identity")
    return dict(D=D, exponent_of_5=k, source_bits=n.bit_length(),
                prehead_prime_support=[2, 5], posthead_depth=D)


def controls():
    rows = []
    for a, c, n, p in ((3, 1, 1, 2), (3, -1, 5, 3), (5, 1, 13, 7)):
        for N in (1, p, 3 * p + 1):
            xs = orbit(n, a, c, N)
            vs = [(a - 2) * x + c for x in xs]
            Z = {(t, Q(v)): Q(1) for t, v in enumerate(vs[:-1])}
            h = {(0, Q(1)): Q(1), (p, Q(1)): Q(-1)}
            E = norm(h) + norm(mul(h, Z))
            require(E <= 2 + 2 * p, "periodic full energy")
            for t in range(N):
                v = vs[t]
                j = v2(v)
                if t + j + 1 <= N:
                    require(2 * vs[t + j + 1] - a**j * (v >> j) == c, "signed unit equation")
            rows.append(dict(a=a, c=c, n=n, p=p, N=N, energy=str(E)))
    # The signed fixed point x=1 has v=0, outside the character chart.
    require(orbit(1, 3, -1, 5) == [1] * 6, "separate signed fixed point")
    return rows


def main():
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    rows = dict(deep_family=[deep_family(D) for D in (3, 5, 7, 9, 15)],
                smooth_preheads=[smooth_preheads(D) for D in (3, 5, 8, 12, 15)],
                rank_census=[rank_census(n) for n in (9, 27, 41, 97, 255)],
                periodic_controls=controls())
    out = (Path(__file__).resolve().parents[1] / 'output' / 'rank_tests.json')
    out.write_text(json.dumps(rows, indent=2) + "\n")
    for row in rows["deep_family"]:
        print("deep", row["D"], row["n"], row["heads"],
              [(x["N"], x["energy"]) for x in row["complete_trials"]])
    print("smooth", rows["smooth_preheads"])
    print("ranks", rows["rank_census"])
    print("periodic controls:", len(rows["periodic_controls"]), "passed")

    return rows


if __name__ == "__main__":
    main()
