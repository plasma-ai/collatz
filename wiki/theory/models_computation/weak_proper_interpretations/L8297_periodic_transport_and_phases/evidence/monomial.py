"""Exact first test of residue-aware invertible three-dimensional pairs.

The b-map sends e_r to 2**weight[b,r] e_(2r+b mod 3).
Log spectral radii are rational cycle means. No floating point is used.
"""

from itertools import product
import json


def cycles(t):
    modulus = (1 << t) - 1
    seen = set()
    out = []
    for start in range(1, modulus):
        if start in seen:
            continue
        path, loc = [], {}
        n = start
        while n and n not in seen and n not in loc:
            loc[n] = len(path)
            path.append(n)
            n = 3 * n % modulus
        if n in loc:
            out.append(path[loc[n]:])
        seen.update(path)
    return out


def cycle_forms(t, n):
    perm, costs = [], []
    for start in range(3):
        state = start
        cost = [0] * 6
        for letter in f"{n:0{t}b}":
            bit = int(letter)
            cost[3 * bit + state] += 1
            state = (2 * state + bit) % 3
        perm.append(state)
        costs.append(cost)
    out, seen = [], set()
    for r in range(3):
        if r in seen:
            continue
        cyc, s = [r], perm[r]
        while s != r:
            cyc.append(s)
            s = perm[s]
        seen.update(cyc)
        out.append(tuple((6 // len(cyc)) * sum(costs[s][j] for s in cyc)
                         for j in range(6)))
    return out


def rate(forms, weight):
    return max(sum(x * y for x, y in zip(row, weight)) for row in forms)


def gauge(weight):
    # Fixed self-loops: 0 --0--> 0 and 2 --1--> 2 fix the common rate.
    c = weight[0]
    if weight[5] != c:
        return False
    h1 = weight[3] - c
    h = [0, h1, h1 + weight[1] - c]
    return all(weight[3*b+r] == c+h[(2*r+b)%3]-h[r]
               for b in range(2) for r in range(3))


def main():
    candidates = list(product(range(-1, 2), repeat=6))
    counts = []
    failures = {}
    for t in (3, 5, 7, 8, 10, 12):
        cs = cycles(t)
        forms = {n: cycle_forms(t, n) for cyc in cs for n in cyc}
        remaining = []
        for weight in candidates:
            for cyc in cs:
                target = rate(forms[cyc[0]], weight)
                bad = next((n for n in cyc if rate(forms[n], weight) != target), None)
                if bad is not None:
                    failures.setdefault(t, (weight, cyc[0], bad, target,
                                             rate(forms[bad], weight)))
                    break
            else:
                remaining.append(weight)
        candidates = remaining
        counts.append(dict(length=t, cycles=len(cs), survivors=len(candidates),
                           gauge=sum(map(gauge, candidates))))
        print(json.dumps(counts[-1]), flush=True)
    print(json.dumps(dict(non_gauge=[w for w in candidates if not gauge(w)],
                          first_failures=failures)))


if __name__ == "__main__":
    main()
