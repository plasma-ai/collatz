"""Selected zero, literal native-map and failed cellwise controls."""

from collections import Counter
from itertools import permutations

from . import cylinders as a
from .cylinders import require
from .matching import matching_count as count
from .matching import matching_modulus


def run():
    out = {}
    for size in (16, 32, 64):
        base = 3
        while 2 ** (base + 1) <= 96 * size:
            base += 1
        generic = []
        for j in range(1, size + 1):
            band = base + j
            past = 2**band + 4
            future = past + 96 * j
            require(
                2**band <= past < future < 2 ** (band + 1),
                "generic counterexample retains the real band",
            )
            require(
                a.valuation(past) == a.valuation(future) == 2,
                "generic counterexample retains current depth",
            )
            generic.append(([future // 4], [past // 4]))
        for modulus in (4, 8, 12):
            require(
                matching_modulus(generic, modulus) == size * (size - 1) * (size - 2),
                "generic binary and ternary refinements have no contraction",
            )
        require(
            matching_modulus(generic, 2 ** (base + size - 1)) == 0,
            "generic counterexample has no terminal collisions",
        )
    out["generic_counterexample_sizes"] = [16, 32, 64]
    abstract = []
    for b in range(5, 11):
        p = 2**b + 4
        future = p if b < 8 else p + 16
        require(
            a.valuation(p) == a.valuation(future) == 2,
            "Exact obligation: a.valuation(p) == a.valuation(future) == 2",
        )
        abstract.append(([future // 4], [p // 4]))
    mu = count(abstract, 2)[0]
    mn = count(abstract, 3)[0]
    W = (4 * mn - mu) // 3
    require(
        (mu, mn, W) == (120, 12, -24), "Exact obligation: (mu, mn, W) == (120, 12, -24)"
    )
    out["signed_zero_control"] = {"mu2": mu, "mu3": mn, "W2": W, "zero_factorial": 6}
    for left, right in (([0, 0, 1], [0, 1, 1, 1]), ([0, 0, 0, 0], [1, 1, 1, 1, 1])):
        f, p = (len(left), len(right))
        edges = [
            (i, j, (-1) ** (x + y))
            for i, x in enumerate(left)
            for j, y in enumerate(right)
        ]
        explicit = sum(
            e[0][2] * e[1][2]
            for e in permutations(edges, 3)
            if len({x[0] for x in e}) == len({x[1] for x in e}) == 3
        )
        dl = sum((-1) ** x for x in left)
        dr = sum((-1) ** x for x in right)
        formula = (f - 2) * (p - 2) * (dl * dl - f) * (dr * dr - p)
        require(explicit == formula, "Exact obligation: explicit == formula")
    for k in range(5):
        q = 2**k
        for u in range(q):
            for v in range(q):
                for i in (0, 1):
                    for j in (0, 1):
                        delta = u + q * i - (v + q * j)
                        require(
                            delta // q & 1 == i ^ j ^ int(u < v),
                            "Exact obligation: delta // q & 1 == i ^ j ^ int(u < v)",
                        )
    bands = []
    differences = Counter()
    for b in range(3, 47):
        F, _ = a.future_set(b)
        P, _, _ = a.past_set(b)
        bands.append(([x // 4 for x in F], [x // 4 for x in P]))
        for x in F:
            differences.update(x - y for y in P)
        if b == 40:
            require(
                1157610476636 in F and 1442575119452 in P,
                "Exact obligation: 1157610476636 in F and 1442575119452 in P",
            )
        if b == 46:
            for x, y in (
                (86964497809404, 85224378852212),
                (95209853112924, 93469734155732),
            ):
                require(
                    x in F and y in P and (x - y == 1740118957192),
                    "Exact obligation: x in F and y in P and (x - y == 1740118957192)",
                )
    require(
        sum(n * (n - 1) for n in differences.values()) == 2,
        "Exact obligation: sum((n * (n - 1) for n in differences.values())) == 2",
    )
    require(
        sum(n * (n - 1) * (n - 2) for n in differences.values()) == 0,
        "Exact obligation: sum((n * (n - 1) * (n - 2) for n in differences.values())) == 0",
    )
    out["original_controls"] = {
        "C2_46": 2,
        "C3_46": 0,
        "band40_nonzero_pair_survives": True,
    }
    raw = []
    for modulus in (512, 1024):
        residues = Counter()
        for difference, multiplicity in differences.items():
            require(difference % 4 == 0, "normalized integer translation")
            residues[(difference // 4) % modulus] += multiplicity
        raw.append(sum(n * (n - 1) * (n - 2) for n in residues.values()))
    require((4 * raw[1] - raw[0]) % 3 == 0, "raw binary character identity")
    raw_phase = (4 * raw[1] - raw[0]) // 3
    raw_defect = 16 * raw_phase - raw[0]
    require(
        (raw[0], raw_phase, raw_defect) == (142753842504, 9647301984, 11602989240),
        "raw factorial counterexample to the proposed binary bound",
    )
    require(raw_defect > 32 * 46**2, "raw bound with A=2 fails")
    out["raw_factorial_failure"] = {
        "B": 46,
        "k": 9,
        "T": raw[0],
        "next": raw[1],
        "phase": raw_phase,
        "defect16": raw_defect,
    }
    local_failures = []
    for k in (2, 3, 4, 8, 10, 15):
        parent = count(bands, k, True)
        child = count(bands, k + 1, True)
        for r, mu in parent.items():
            mn = child.get(r, 0) + child.get(r + 2**k, 0)
            require((4 * mn - mu) % 3 == 0, "Exact obligation: (4 * mn - mu) % 3 == 0")
            W = (4 * mn - mu) // 3
            defect16 = 16 * W - mu
            if defect16 > 32 * 46**2:
                local_failures.append(
                    {
                        "B": 46,
                        "k": k,
                        "r": r,
                        "mu": mu,
                        "next": mn,
                        "W": W,
                        "defect16": defect16,
                    }
                )
    out["pointwise_failure_count"] = len(local_failures)
    out["largest_pointwise_failures"] = sorted(
        local_failures, key=lambda r: r["defect16"], reverse=True
    )[:8]
    z = 4
    for _ in range(30):
        require(a.valuation(z) == 2, "Exact obligation: a.valuation(z) == 2")
        z = (9 * z - 4) // 8
        require(z == 4, "Exact obligation: z == 4")
    require(
        count([([1], [1])], 4)[0] == 0,
        "Exact obligation: count([([1], [1])], 4)[0] == 0",
    )
    q_a, q_p = (32380, 32188)
    q_af = (25 * q_a + 4) // 8
    q_pf = (25 * q_p + 4) // 8
    require(
        (q_af, q_pf) == (101188, 100588),
        "Exact obligation: (q_af, q_pf) == (101188, 100588)",
    )
    require(
        (q_a - q_p, q_af - q_pf) == (192, 600),
        "Exact obligation: (q_a - q_p, q_af - q_pf) == (192, 600)",
    )
    require(
        all(x % 3 == 1 and a.valuation(x) == 2 for x in (q_a, q_p, q_af, q_pf)),
        "Exact obligation: all((x % 3 == 1 and a.valuation(x) == 2 for x in (q_a, q_p, q_af, q_pf)))",
    )
    require(
        (16 * q_p - 8) // 125 == 4120 and (16 * q_p - 8) % 125 == 0,
        "Exact obligation: (16 * q_p - 8) // 125 == 4120 and (16 * q_p - 8) % 125 == 0",
    )
    out["native_controls"] = {
        "signed_fixed_anchor": 4,
        "quinary_pair": [q_a, q_p, q_af, q_pf],
    }
    return out
