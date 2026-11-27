"""Check retained witnesses without repeating the phase-assignment search."""

from itertools import permutations

from .cylinders import direct_past, require, targets, valuation
from .matching import zero_matching
from .phases import child_cumulants, phase_polynomial, rectangles, value


def phases(all_bands, models):
    for model in models:
        B, m = model["B"], model["m"]
        bands = all_bands[: B - 2]
        rects = rectangles(bands, m)
        G = phase_polynomial(rects)
        require(G == model["G"], "actual weighted polynomial")
        require(G[0] == zero_matching(bands, m), "coarse matching count")
        require(sum(G) == 27 * zero_matching(bands, 3 * m), "selected child")
        children = []
        for shift in range(3):
            cs = [child_cumulants(f, p, shift) for _, _, f, p in rects]
            children.append(value(tuple(sum(c[i] for c in cs) for i in range(3))))
        require(children == model["actual_children"], "three actual phases")
        require(
            9 * sum(children) - G[0] == model["equal_child_excess_ninth"],
            "phase-symmetrization defect",
        )
        assignment = {
            (r["b"], r["u"]): r["permutation"] for r in model["phase_assignment"]
        }
        require(
            all(sorted(p) == [0, 1, 2] for p in assignment.values()),
            "digit assignments are permutations",
        )
        lifted = []
        changed = 0
        for b, (F, P) in enumerate(bands, 3):
            pp = []
            for p in P:
                digit = p // m % 3
                perm = assignment.get((b, p % m), [0, 1, 2])
                new = p + (perm[digit] - digit) * m
                require(
                    new % m == p % m and new // (3 * m) == p // (3 * m),
                    "lift preserves coarse residue and high quotient",
                )
                require(2**b <= 4 * new < 2 ** (b + 1), "literal lift stays in band")
                require(
                    valuation(4 * new) == valuation(4 * p), "current depth preserved"
                )
                changed += new != p
                pp.append(new)
            require(len(set(pp)) == len(P), "past coordinates remain distinct")
            lifted.append((F, pp))
        require(changed == model["changed_past_values"], "specified phase lift")
        require(zero_matching(lifted, m) == G[0], "coarse matching graph preserved")
        relaxed = zero_matching(lifted, 3 * m)
        require(relaxed == model["relaxed_zero_child"], "witnessed relaxed child")
        require(9 * relaxed - G[0] == model["relaxed_defect"], "relaxed defect")
        for row in model["invalid_past_witnesses"]:
            b, old, new = row["b"], row["p_old"], row["p_new"]
            require(old // 4 in bands[b - 3][1], "original past witness belongs")
            d = old // (4 * m) % 3
            perm = assignment[(b, (old // 4) % m)]
            require(new == old + 4 * (perm[d] - d) * m, "specified altered integer")
            require(row["K"] == targets(b)[1], "full past threshold")
            require(not direct_past(new, row["K"]), "altered integer fails full past")
    return len(models)


def mixed(all_bands, model):
    B, m = model["B"], model["m"]
    bands = all_bands[: B - 2]
    actual = []
    for b, (F, P) in enumerate(bands, 3):
        by = {}
        for p in P:
            by.setdefault(p % m, []).append(p)
        for a in F:
            for p in by.get(a % m, []):
                actual.append({"b": b, "a": 4 * a, "p": 4 * p, "tau": a - p})
    require(actual == model["edges"], "complete fourteen-edge mixed witness")
    counts = []
    for modulus in (m, 2 * m, 3 * m):
        selected = [e for e in actual if e["tau"] % modulus == 0]
        count = sum(
            1
            for tt in permutations(selected, 3)
            if len({e["a"] for e in tt}) == len({e["p"] for e in tt}) == 3
        )
        require(count == zero_matching(bands, modulus), "literal mixed triples")
        counts.append(count)
    require(counts == model["counts"] == [1584, 888, 228], "mixed local failure")
    require(
        4 * counts[1] > counts[0] and 9 * counts[2] > counts[0],
        "both one-digit no-toll choices fail",
    )
    return counts
