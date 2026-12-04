"""Fixed scheduled witnesses, local repairs and eight matched-conductor cells."""
from itertools import permutations
from math import prod

from .schedule_control import check_witness, comps, numer, orbit, targets


def need(ok, label):
    if not ok:
        raise RuntimeError(label)


def low(n):
    need(n > 0, "positive low-bit argument")
    return n & -n


def edge(n, alpha, m=3):
    z = m * n + low(n)
    return z // (1 << alpha) if z % (1 << alpha) == 0 else None


def total_edge(n, alpha, m=3):
    a, b = edge(n, alpha, m), edge(n + 1, alpha, m)
    return a is not None and b is not None and abs(a - b) <= 1


def matrices(alpha, ns):
    return [
        [[int(edge(n + b, a) == ns[(i + 1) % len(ns)] + c)
          for c in range(2)] for b in range(2)]
        for i, (a, n) in enumerate(zip(alpha, ns))
    ]


def matrix_product(ms):
    p = [[1, 0], [0, 1]]
    for q in ms:
        p = [[int(any(p[i][k] and q[k][j] for k in range(2)))
              for j in range(2)] for i in range(2)]
    return p


def paths(alpha, n):
    out = [n]
    for a in alpha:
        z = edge(out[-1], a)
        need(z is not None, "ordinary finite path")
        out.append(z)
    return out


def run():
    out = {}
    witnesses = [
        ((5, 3, 1), (1, 1, 1, 4, 2, 1)),
        ((9, 7, 3), (1, 2, 2, 6, 3, 2)),
        ((23, 37, 19), (1, 4, 2, 3, 13, 5)),
        ((5, 7, 5, 5, 3), (1, 1, 3, 2, 2, 2, 6, 1, 4, 2)),
    ]
    out["witness_scope"] = []
    for ms, e in witnesses:
        w = check_witness(ms, e)
        t = len(ms)
        need(not w["targets"], "target-free schedule")
        out["witness_scope"].append({
            "m": ms, "a": w["a"], "t": t, "a_lt_2t": w["a"] < 2*t,
            "avoids_one": min(w["x"]) > 1,
            "all_coordinates_prime_to_3": all(x % 3 for x in w["x"]),
            "same_3_conductors": prod(ms) == 3**t,
        })
    need(all(not targets(p, 14) for p in permutations((23, 37, 19))),
         "all six schedule orderings")

    # Correct weight recurrence uses the NEXT multiplier, not the current one.
    cs = (703, 152, 4096)
    ms, alpha = (23, 37, 19), (3, 9, 2)
    need(all(ms[j + 1]*cs[j + 1] == (1 << alpha[j])*cs[j] for j in range(2)),
         "correct schedule weight recurrence")
    need(ms[0]*cs[1] != (1 << alpha[0])*cs[0], "wrong-index counterexample")
    out["weight_index"] = {"c": cs, "wrong_sides": [ms[0]*cs[1], 8*cs[0]]}

    # The small schedule counterexample really is a total adjacent strip.
    pairs, aa, mm = ((3, 4), (2, 3), (4, 5)), (3, 1, 1), (5, 3, 1)
    images = [tuple(edge(x, a, m) for x in pair)
              for pair, a, m in zip(pairs, aa, mm)]
    need(all(set(images[i]) == set(pairs[(i+1) % 3]) for i in range(3)),
         "total scheduled strip")
    need(images == [(2, 3), (4, 5), (4, 3)], "scheduled reversal")
    out["scheduled_adjacent_strip"] = {"pairs": pairs, "images": images}
    # Finite first test of the separate all-integer algebraic classification.
    reversals = []
    for n in range(1, 4097):
        for a in range(1, 14):
            if total_edge(n, a) and edge(n, a) > edge(n + 1, a):
                need(n % 16 == 8 and a == 2, "3-specific reversal type")
                z = edge(n+1, a)
                need(z % 4 == 3, "terminal lower endpoint 3 mod 4")
                need(not any(total_edge(z, b) for b in range(1, 18)),
                     "no total following edge in tested exponents")
                reversals.append(n)
    out["constant_3_local_check"] = {"n_max": 4096, "reversals": len(reversals)}

    # Adding 3-coprime vertices cannot repair a zero cyclic binary product.
    aa, ns = (2, 1, 2), (9, 7, 11)
    mats = matrices(aa, ns)
    need(mats == [[[1, 0], [0, 1]], [[1, 0], [0, 0]], [[0, 0], [0, 1]]],
         "known incompatible binary edges")
    filtered = [
        [[mats[i][b][c] * int((ns[i]+b) % 3 != 0)
          * int((ns[(i+1) % 3]+c) % 3 != 0) for c in range(2)] for b in range(2)]
        for i in range(3)
    ]
    need(matrix_product(mats) == matrix_product(filtered) == [[0, 0], [0, 0]],
         "3-unit filter does not repair the binary obstruction")
    out["binary_filter"] = {"original": mats, "filtered": filtered}

    # Even k makes BOTH starts of the ordinary bracketing counterexample
    # prime to 3; every later value is automatically prime to 3 as well.
    aa = (1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1, 1, 2, 3, 4)
    k, n = 36, 31 << 36
    p, q = paths(aa, n), paths(aa, n+1)
    need(all(x % 3 and x//low(x) > 1 for x in p+q), "3-units and nontrivial cores")
    need(p[-1] == 251 << (k-3) and q[-1] == 3**17*31*(1 << (k-27))+128,
         "exact bracketing endpoints")
    need(p[-1] > n+1 and q[-1] < n, "strict bracketing")
    need(601**17 < (1 << 27)*200**17, "cycle minimum below 200")
    descents = []
    for start in range(3, 200, 2):
        x, steps = start, 0
        while x >= start and steps < 1000:
            y = 3*x+1
            x = y//low(y)
            steps += 1
        need(x < start, "every possible nontrivial cycle minimum descends")
        descents.append(steps)
    out["bracketing_with_3_units"] = {
        "starts": [n, n+1], "ends": [p[-1], q[-1]],
        "seam_defects": [p[-1]-(n+1), q[-1]-n],
        "candidate_minima": len(descents), "max_descent_steps": max(descents),
    }

    # Repair the scope defect at fixed t=5: replace one 3,3 pair by 9,1.
    # This preserves both 3-conductors and permits the original a<2t window.
    # The test asks for complete sources avoiding 1, not just rational rows.
    balanced = []
    for distance in range(1, 5):
        ms = [3]*5
        ms[0], ms[distance] = 9, 1
        ms = tuple(ms)
        for a in (8, 9):
            D, M = (1 << a)-3**5, (1 << a)+3**5
            hits, tested = [], 0
            for e in comps(2*a, 10):
                tested += 1
                r = numer(ms, e)
                if r % (D*M):
                    continue
                xs = orbit(ms, e, r//(D*M))
                if min(xs) <= 1 or xs[5] < xs[0]:
                    continue
                if any(all(xs[i] == xs[(i+p) % 10] for i in range(10)) for p in (1, 2, 5)):
                    continue
                h = [sum(e[i:i+5])-a for i in range(5)]
                if len(set(map(abs, h))) < 2:
                    continue
                hits.append(check_witness(ms, e))
            balanced.append({"m": ms, "a": a, "tested": tested, "sources": hits,
                             "target_count": len(targets(ms, a))})
    need(sum(len(w["sources"]) for w in balanced) == 1, "exact balanced test count")
    w = balanced[0]["sources"][0]
    need(w["x"] == [17, 77, 39, 59, 89, 67, 151, 19, 29, 11], "balanced source")
    need(w["D"] == 13 and w["M"] == 499 and w["a"] < 10, "matched conductors and slope")
    native_targets = []
    for v in w["targets"]:
        rho = numer(w["m"], v)
        yy = orbit(w["m"], v, rho//13)
        need(rho % 13 == 0 and all(y > 1 for y in yy), "positive full-D target")
        need(len(set(yy)) == 5, "target primitive value period five")
        native_targets.append({"v": v, "rho": rho, "y": yy, "ranks": [5, sum(v)]})
    need(not targets((3,)*5, 8), "constant-3 target cell still empty")
    # A periodic diagonal slope normalization exists, but its forcing varies.
    lam = (3, 1, 3, 3, 3)
    forcing = tuple(lam[(i+1) % 5] for i in range(5))
    need(all(lam[(i+1) % 5]*w["m"][i] == 3*lam[i] for i in range(5)),
         "constant-3 slope conjugation")
    z = [lam[i % 5]*x for i, x in enumerate(w["x"])]
    need(all((1 << w["e"][i])*z[(i+1) % 10] == 3*z[i]+forcing[i % 5]
             for i in range(10)), "transformed forcing retained exactly")
    out["balanced_schedule_repair"] = balanced
    out["balanced_targets"] = native_targets
    out["balanced_slope_normalization"] = {"lambda": lam, "forcing": forcing, "z": z}
    return out
