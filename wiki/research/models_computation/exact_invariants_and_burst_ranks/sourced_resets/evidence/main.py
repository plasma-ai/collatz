"""Exact evidence for L5114, L5115 and source-dependent burst resets.

From the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence/main.py

The only mode runs the full finite panels described in evidence/_index.md.
All inputs are embedded integers or rationals. The proofs establish the
infinite source tails and universal obstruction; no finite panel replaces
those arguments. Runtime is a few seconds or less, with no solver, network
access, or cached premise. Disposable output goes to output/.
"""

from collections import defaultdict
from fractions import Fraction
from math import gcd
import json
from pathlib import Path

from tools import Checker, evidence_parser


checks = 0
CHECKER = Checker(quiet=True)


def require(value, label):
    global checks
    checks += 1
    if not CHECKER.check(label, bool(value)):
        raise RuntimeError(label)


def val(n, p):
    if n == 0:
        raise ValueError("zero has no finite valuation")
    n = abs(n)
    r = 0
    while n % p == 0:
        r += 1
        n //= p
    return r


def pi(n):
    require(n > 0 and n % 2 == 1, "positive odd representative")
    k = val(n + 1, 2)
    unit = (n + 1) // 2**k
    s = val(unit, 3)
    return k + s, unit // 3**s


def q(y):
    j, v = y
    m = 3**j * v - 1
    return pi(m // 2**val(m, 2))


def kept_edge(y, z):
    j, v = y
    if z == (1, 1):
        return False
    if j == 1:
        return z[0] == 1
    return z[0] == j and 2**(j + 1) * z[1] == 3**j * v + 1


def block(y):
    result = [y]
    seen = {y}
    while True:
        z = q(result[-1])
        if not kept_edge(result[-1], z):
            return result, None if z == (1, 1) else z
        j, v = result[-1]
        if j == 1:
            require(4 * (z[1] - 1) <= 3 * (v - 1), "low-layer descent")
        else:
            c = 3**j - 2**(j + 1)
            require(2**(j + 1) * (c*z[1] + 1)
                    == 3**j * (c*v + 1), "expanding residual identity")
            require(val(c*z[1] + 1, 2) == val(c*v + 1, 2) - j - 1,
                    "binary reserve consumption")
        require(z not in seen, "transient block has no repetition")
        seen.add(z)
        result.append(z)


def center(h):
    return Fraction(-(3**h + 2**(h+1)), 3**(h+2) - 2**(h+4))


def near_center(c, binary_precision, ternary_precision):
    mod = 2**binary_precision * 3**ternary_precision
    v = (c.numerator * pow(c.denominator, -1, mod)) % mod
    require(v > 0 and gcd(v, 6) == 1, "positive CRT source")
    return v, mod


def evaluate(poly, v):
    out = 0
    for coefficient in reversed(poly):
        out = out*v + coefficient
    return out


def burst_control(n, multiplier, offset):
    while n % 2:
        n = (multiplier*n + offset) // 2
    return n // 2**val(n, 2)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    states = 0
    edges = 0
    longest = [0, None]
    for j in range(1, 13):
        for v in range(1, 4096):
            if gcd(v, 6) != 1 or (j, v) == (1, 1):
                continue
            path, _ = block((j, v))
            require(len(path) <= 4 + 3*(v-1).bit_length(),
                    "integer enclosure of logarithmic length bound")
            if j >= 2:
                c = 3**j - 2**(j+1)
                require(len(path) == 1 + (val(c*v+1, 2)-1)//(j+1),
                        "exact constant-layer run bound")
            states += 1
            edges += len(path)-1
            if len(path) > longest[0]:
                longest = [len(path), [j, v]]

    panel = [(j, v) for j in range(1, 9) for v in range(1, 128)
             if gcd(v, 6) == 1 and (j, v) != (1, 1)]
    occupation = defaultdict(Fraction)
    for y in panel:
        path, _ = block(y)
        mass = Fraction(1, 2**y[0] * y[1]**2)
        for x in path:
            occupation[x] += mass
    energy = sum((mass*mass for mass in occupation.values()), Fraction())
    require(energy < 64, "finite panel energy below full proved bound")
    # All omitted j>8 or v>=128 contribute at most this much to the norm.
    norm_tail = Fraction(8, 2**8) + Fraction(2*(7+4), 2**7)

    # Exact decomposition into maximal kept blocks for the same actual paths.
    total_resets = 0
    maximum_full_path = 0
    for start in panel:
        native = []
        y = start
        seen = set()
        while y != (1, 1):
            require(y not in seen and len(native) < 10000,
                    "declared finite path panel must complete")
            seen.add(y)
            native.append(y)
            y = q(y)
        rebuilt = []
        y = start
        while y is not None:
            segment, y = block(y)
            rebuilt.extend(segment)
            total_resets += y is not None
        require(rebuilt == native, "all visits preserved by exact block decomposition")
        maximum_full_path = max(maximum_full_path, len(native))

    pair_examples = []
    for h in range(3, 10):
        c = center(h)
        require(c < 0 and c > -1 and gcd(c.denominator, 6) == 1,
                "admissible negative pair center")
        for repetitions in range(1, 7):
            v, _ = near_center(c, (h+4)*repetitions + 8, h+8)
            start = v
            for _ in range(repetitions):
                y = (2, v)
                z = q(y)
                require(z[0] == h and 2**(h+1)*z[1] == 9*v+1,
                        "first actual reset edge")
                nxt = q(z)
                require(nxt[0] == 2 and 8*nxt[1] == 3**h*z[1]+1,
                        "second actual reset edge")
                require(not kept_edge(y, z) and not kept_edge(z, nxt),
                        "both edges survive transient elimination")
                for j, unit in (y, z, nxt):
                    residual = (3**j - 2**(j+1))*unit+1
                    require((val(residual, 2), val(residual, 3)) == (3, 2),
                            "local two-prime reserves remain unchanged")
                require(2**(h+4)*nxt[1]
                        == 3**(h+2)*v + 3**h + 2**(h+1),
                        "two-reset affine composition")
                require(nxt[1] > v, "real growth through reset pair")
                v = nxt[1]
            pair_examples.append({"h": h, "repetitions": repetitions,
                                  "initial_unit": str(start), "final_unit": str(v)})

    # A finite repair including earlier pair centers is defeated by a new center.
    polynomials = [(1, 1), (-1, 8), (43, 115), (113, 473),
                   (1, 11), (1, 49), (1, 0, 1)]
    h = 6
    c = center(h)
    valuations = []
    for polynomial in polynomials:
        value = evaluate(polynomial, c)
        require(value != 0, "selected center avoids every polynomial root")
        valuations.append((val(value.numerator, 2)-val(value.denominator, 2),
                           val(value.numerator, 3)-val(value.denominator, 3)))
    precision_2 = max(a for a, _ in valuations) + h + 5
    precision_3 = max(b for _, b in valuations) + 1
    v0, modulus = near_center(c, precision_2, precision_3)
    for t in range(16):
        v = v0 + t*modulus
        final = q(q((2, v)))
        require(final[0] == 2 and final[1] > v, "repaired-profile reset path")
        for polynomial, expected in zip(polynomials, valuations):
            for unit in (v, final[1]):
                value = evaluate(polynomial, unit)
                require((val(value, 2), val(value, 3)) == expected,
                        "all finite polynomial valuation corrections unchanged")

    # Even the complete family of two-burst centers has a four-burst reset.
    four_center = Fraction(-45811, 144379)
    require(3**11 - 2**15 == 144379, "four-burst expanding denominator")
    require(729*43 + 128*113 == 45811, "four-burst affine offset")
    four_examples = []
    for repetitions in range(1, 7):
        v, _ = near_center(four_center, 15*repetitions + 13, 10)
        start = v
        for _ in range(repetitions):
            y = (2, v)
            for target_layer in (3, 2, 4, 2):
                z = q(y)
                require(z[0] == target_layer, "four-burst actual itinerary")
                require(not kept_edge(y, z), "four-burst edges are all resets")
                y = z
            final = y[1]
            require(2**15*final == 3**11*v + 45811, "four-burst composition")
            require(final > v, "four-burst real expansion")
            for unit in (v, final):
                require(val(9*unit+1, 2) == 4
                        and val(1-8*unit, 2) == 0,
                        "binary dominance for every h above four")
                require(val(9*unit+1, 3) == 0
                        and val(1-8*unit, 3) == 4,
                        "ternary dominance for every h above four")
                for h in range(3, 101):
                    residual = (3**(h+2)-2**(h+4))*unit + 3**h+2**(h+1)
                    expected = (11, 3) if h == 3 else (4, 9) if h == 4 else (4, 4)
                    require((val(residual, 2), val(residual, 3)) == expected,
                            "entire pair-profile vector fixed on exact cell")
            v = final
        four_examples.append({"repetitions": repetitions,
                              "initial_unit": str(start), "final_unit": str(v)})

    # Adjacent pairs make the four-edge amplification unbounded with h.
    adjacent_examples = []
    for h in range(3, 13):
        g = h+1
        bh, bg = 3**h+2**(h+1), 3**g+2**(g+1)
        den = 3**(h+g+4)-2**(h+g+8)
        num = 3**(g+2)*bh+2**(h+4)*bg
        c = Fraction(-num, den)
        require(center(h) < c < center(g), "composite center between adjacent roots")
        require(gcd(c.denominator, 6) == 1, "composite center is integral at both primes")
        av, bv = 9*c+1, 1-8*c
        a2 = val(av.numerator, 2)-val(av.denominator, 2)
        b3 = val(bv.numerator, 3)-val(bv.denominator, 3)
        expected = {}
        for k in range(3, max(a2, b3)+31):
            value = (3**(k+2)-2**(k+4))*c+3**k+2**(k+1)
            require(value != 0, "composite center avoids every tested pair root")
            expected[k] = (val(value.numerator, 2)-val(value.denominator, 2),
                           val(value.numerator, 3)-val(value.denominator, 3))
            if k > max(a2, b3):
                require(expected[k] == (a2, b3), "uniform infinite pair-tail values")
        r = h+g+8 + max(x for x, _ in expected.values()) + 2
        s = max(y for _, y in expected.values()) + 2
        v, _ = near_center(c, r, s)
        start = v
        y = (2, v)
        for layer in (h, 2, g, 2):
            z = q(y)
            require(z[0] == layer and not kept_edge(y, z), "general four-reset itinerary")
            y = z
        final = y[1]
        require(2**(h+g+8)*final == 3**(h+g+4)*start+num,
                "general four-reset affine identity")
        for unit in (start, final):
            require((val(9*unit+1, 2), val(9*unit+1, 3)) == (a2, 0),
                    "general binary tail dominance coefficient")
            require((val(1-8*unit, 2), val(1-8*unit, 3)) == (0, b3),
                    "general ternary tail dominance coefficient")
            for k, pair in expected.items():
                value = (3**(k+2)-2**(k+4))*unit+3**k+2**(k+1)
                require((val(value, 2), val(value, 3)) == pair,
                        "general complete correction record unchanged")
        adjacent_examples.append({"h": h, "g": g,
                                  "initial_unit": str(start), "final_unit": str(final)})

    for g in range(3, 15):
        for h in range(g+1, 20):
            dg, bg = 3**(g+2)-2**(g+4), 3**g+2**(g+1)
            dh, bh = 3**(h+2)-2**(h+4), 3**h+2**(h+1)
            resultant = dh*bg - dg*bh
            require(resultant == 34*(3**h*2**g-3**g*2**h), "pair-center resultant")
            require((val(resultant, 2), val(resultant, 3)) == (g+1, g),
                    "resultant valuations")

    cycles = [(3, -1, [5]), (3, -1, [17, 41]),
              (5, 1, [13]), (5, 1, [17, 27])]
    for multiplier, offset, cycle in cycles:
        for index, n in enumerate(cycle):
            require(burst_control(n, multiplier, offset)
                    == cycle[(index+1) % len(cycle)], "actual control cycle")
        for horizon in (1, 2, 7, 20):
            counts = defaultdict(int)
            for start in cycle:
                n = start
                for _ in range(horizon):
                    counts[n] += 1
                    n = burst_control(n, multiplier, offset)
            require(sum(count*count for count in counts.values())
                    == len(cycle)*horizon*horizon, "control energy")
    require((9*1-1)//8 == 1 and 1-1 == 0,
            "minus-map positive fixed point has zero binary reserve")
    for horizon in (1, 2, 7, 20):
        # K=0 on a ray: every local block has one vertex, but full energy grows.
        occupation_ray = {vertex: 1 for vertex in range(horizon)}
        require(sum(mass*mass for mass in occupation_ray.values()) == horizon,
                "local finite blocks do not remove the infinite-ray control")
    result = {"checks": checks, "state_panel": states, "kept_edges": edges,
              "longest_panel_block": longest, "source_panel": len(panel),
              "occupation_support": len(occupation), "panel_energy": str(energy),
              "panel_energy_decimal": float(energy), "norm_tail_bound": str(norm_tail),
              "pair_examples": pair_examples, "finite_profile_valuations": valuations,
              "four_burst_examples": four_examples,
              "adjacent_pair_examples": adjacent_examples,
              "panel_reset_edges": total_resets, "maximum_full_path": maximum_full_path}
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items()
                      if isinstance(value, (int, float))}, indent=2))
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
