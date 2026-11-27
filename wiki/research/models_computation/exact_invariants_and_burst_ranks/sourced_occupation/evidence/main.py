"""Finite exact checks for sourced burst occupation and claims L5130/L5131.

From the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence/main.py

Check the 167-state panel j<=8, v<=63, inverse exponents through 60 and
rational bounds on their infinite tails; the stated power-cone witness
families; the low-layer mod-nine rule; carry-overlap and unequal-time
mergers; four actual control cycles and a directed ray. All integer and
rational inputs are embedded. The standard library and tools.Checker suffice.
Expected runtime is a few seconds or less. The full run is the only mode.
Infinite conclusions rest on the accompanying proofs, not extrapolation.
Disposable enclosures are written to output/ and never read as premises.
"""

import json
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise RuntimeError(label)


def val(n, p):
    require(n > 0, "valuation domain")
    r = 0
    while n % p == 0:
        n //= p
        r += 1
    return r, n


def pi(n):
    require(n > 0 and n % 2 == 1, "positive odd domain")
    k, unit = val(n + 1, 2)
    s, v = val(unit, 3)
    return k + s, v


def q(y):
    j, v = y
    require(j >= 1 and v > 0 and gcd(v, 6) == 1, "state domain")
    _, m = val(3**j * v - 1, 2)
    return pi(m)


def atom(y):
    j, v = y
    return Fraction(1, 2**j * v**2)


def incoming(x, cutoff):
    h, u = x
    result = {}
    for i in range(1, h + 1):
        m = 2**i * 3**(h - i) * u - 1
        for ell in range(1, cutoff + 1):
            j, v = val(2**ell * m + 1, 3)
            if not j:
                continue
            y = j, v
            require(y not in result, "incoming states counted twice")
            require(q(y) == x, "inverse edge")
            result[y] = i, ell
    return result


def tail_bound(x, cutoff):
    # a(y) <= (3^j v)^(-1/2); group consecutive ell in pairs.
    # For even cutoff E, the ell=E+2k+1,E+2k+2 terms total
    # < 3 * 2^(-E/2) / sqrt(m). Replace sqrt(m) by floor(sqrt(m)).
    require(cutoff % 2 == 0, "even tail cutoff")
    h, u = x
    return sum((Fraction(3, 2**(cutoff // 2) * isqrt(
        2**i * 3**(h - i) * u - 1)) for i in range(1, h + 1)), Fraction())


def first_high(y):
    x = q(y)
    path = [y, x]
    while x != (1, 1) and x[0] == 1:
        previous = x
        x = q(x)
        path.append(x)
        if x[0] == 1:
            require(x[1] < previous[1], "low layer must descend")
    return x, path


def burst_control(n, multiplier, offset):
    require(n > 0 and n % 2 == 1, "control positive odd domain")
    steps = 0
    while n % 2:
        n = (multiplier * n + offset) // 2
        steps += 1
        require(n > 0 and steps <= 10000, "unfinished control odd run")
    return val(n, 2)[1]


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    panel = [(j, v) for j in range(1, 9) for v in range(1, 64)
             if gcd(v, 6) == 1 and (j, v) != (1, 1)]
    inverse_count = 0
    cutoff = 60
    intervals = []
    for x in panel:
        inv = incoming(x, cutoff)
        inverse_count += len(inv)
        finite = sum((atom(y) for y in inv if y != (1, 1)), Fraction())
        scale = 2**80
        floor = finite.numerator * scale // finite.denominator
        tail = tail_bound(x, cutoff)
        tail_ceil = (tail.numerator * scale + tail.denominator - 1) // tail.denominator
        intervals.append({"x": x, "lower": str(Fraction(floor, scale)),
                          "upper": str(Fraction(floor + 1 + tail_ceil, scale))})
        for y in panel:
            if q(y) == x:
                require(y in inv, "finite direct/inverse agreement")
    outside_targets = 0
    for y in panel:
        x = q(y)
        require(y in incoming(x, cutoff), "direct edge retained outside panel")
        outside_targets += x not in panel and x != (1, 1)

    progression_checks = 0
    for m in range(1, 100, 2):
        if m % 3 == 0:
            require(all((2**ell * m + 1) % 3 for ell in range(1, 30)),
                    "no inverse at multiple of three")
            continue
        for r in range(1, 7):
            d = 2 * 3**(r - 1)
            roots = [ell for ell in range(1, d + 1)
                     if (pow(2, ell, 3**r) * m + 1) % (3**r) == 0]
            require(len(roots) == 1, "one valuation progression")
            e = roots[0]
            lifts = [e + t * d for t in range(3)]
            require(sum((pow(2, ell, 3**(r + 1)) * m + 1)
                        % (3**(r + 1)) == 0 for ell in lifts) == 1,
                    "one excluded lift")
            progression_checks += 1

    family_one = []
    for j in range(3, 130, 2):
        u = (3**j + 1) // 4
        require(q((j, 1)) == (1, u), "first one-step family")
        # An unequal-time merger of ORIGINAL source atoms.
        require(q(q((j, 1))) == q((j + 1, 1)), "unequal-time merger")
        shared = q((j + 1, 1))
        if shared != (1, 1):
            left, right = atom((j, 1)), atom((j + 1, 1))
            require((left + right)**2 - left**2 - right**2
                    == Fraction(1, 4**j), "original-atom cross term")
        m = (3**j - 1) // 2
        require(val(2*m + 1, 3) == (j, 1), "earliest progression spike")
        # With geometric ell weight q=1/2, a uniform density saving 1/d
        # misses the actual first term 1/2 by a factor at least d/2.
        d = 2*3**(j-1)
        require(Fraction(1, 2) > Fraction(1, d), "density proxy fails")
        if j % 16 == 3:
            target = 2, (3**(j + 1) + 15) // 96
            endpoint, path = first_high((j, 1))
            require(endpoint == target and len(path) == 3,
                    "first-return outward family")
            family_one.append({"j": j, "target": target})

    family_two = []
    for h in range(3, 130):
        if h % 6 in (1, 3):
            v = (2**(h + 1) - 1) // 3
            require(q((1, v)) == (h, 1), "second one-step family")
        if h % 18 in (5, 11):
            v = (2**(h + 1) - 1) // 9
            require(gcd(v, 6) == 1, "primitive high-return source")
            endpoint, path = first_high((2, v))
            require(endpoint == (h, 1) and len(path) == 2,
                    "first-return inward family")
            family_two.append({"h": h, "source": [2, v]})

    phase_five = []
    for j in (19, 147, 275, 403):
        u = (3**(j+1) + 15)//96
        w = (3**(j+2) + 77)//256
        require(u % 16 == 15 and u % 5 == 1 and w % 5 == 0,
                "phase-five original spike classes")
        path = [(j, 1)]
        for _ in range(3):
            path.append(q(path[-1]))
        require(path == [(j, 1), (1, (3**j + 1)//4), (2, u), (2, w)],
                "three-step phase-five escape")
        actual = 2**j - 1
        require(pi(actual) == path[0], "original integer address")
        for target in path[1:]:
            actual = burst_control(actual, 3, 1)
            require(pi(actual) == target, "actual integer phase-five bursts")
        phase_five.append({"j": j, "target": [2, w]})
    for h in range(11, 156, 36):
        v = (2**(h+1) - 1)//9
        require(v % 5 == 0 and q((2, v)) == (h, 1),
                "phase-five inward family")
    require(pow(3, 128, 512) == 1, "phase-five period certificate")
    require(pow(3, 20, 1536) == 1425, "phase-five base residue")

    low_checks = 0
    for u in range(7, 2000, 6):
        exponents = []
        for ell in (1, 3, 5):
            j, v = val(2**ell * (2*u - 1) + 1, 3)
            if j == 1 and v % 3 == 1:
                exponents.append(ell)
        require(len(exponents) == 1, "one core exponent class modulo six")
        e = exponents[0]
        require(e != 1 or u >= 19, "core minimum for exponent one")
        for ell in range(1, 61):
            j, v = val(2**ell * (2*u - 1) + 1, 3)
            require((j == 1 and v % 3 == 1)
                    == (ell % 6 == e % 6), "complete core progression")
        low_checks += 1
    require(Fraction(57, 74)**3 < Fraction(7, 8)**5,
            "core numerator rational bound")
    require(2**18 > 12**5, "core geometric tail rational bound")

    compatibility_checks = 0
    for x in panel:
        h, _ = x
        for y, (i, ell) in incoming(x, 30).items():
            j, _ = y
            r = min(j, h-i)
            if r:
                require(ell % (2*3**(r-1)) == 0,
                        "adjacent ternary overlap requires long exponent")
                compatibility_checks += 1

    controls = [(3, -1, [5]), (3, -1, [17, 41]),
                (5, 1, [13]), (5, 1, [17, 27])]
    for multiplier, offset, cycle in controls:
        for k, n in enumerate(cycle):
            require(burst_control(n, multiplier, offset)
                    == cycle[(k+1) % len(cycle)], "actual control cycle")
        for horizon in (1, 2, 5, 10):
            # Put one positive original atom at every cycle vertex.
            occupations = defaultdict(int)
            for n in cycle:
                x = n
                for _ in range(horizon):
                    occupations[x] += 1
                    x = burst_control(x, multiplier, offset)
            require(sum(v*v for v in occupations.values())
                    == len(cycle)*horizon**2, "cycle sourced growth")
    for horizon in (1, 2, 5, 10):
        # One fixed original atom travels along a distinct infinite ray.
        occupations = defaultdict(int)
        vertex = 0
        for _ in range(horizon):
            occupations[vertex] += 1
            vertex += 1
        require(sum(v*v for v in occupations.values()) == horizon,
                "ray squared norm")

    # Sparse-composition first test: the two simplest bad families cannot
    # directly concatenate outside the root on this finite exponent panel.
    for j in range(1, 100, 2):
        for h in range(1, 100, 2):
            require((3**(j+1) + 7 == 2**(h+3)) == (j == h == 1),
                    "first sparse intersection test")

    require(len(panel) == 167, "complete declared source panel")
    require(inverse_count == 20130, "complete declared incoming panel")
    require(outside_targets == 100, "declared outgoing boundary retained")
    require(progression_checks == 198, "complete progression parameter range")
    require(low_checks == 333, "complete low-core target range")
    require(compatibility_checks == 8820, "complete carry-overlap panel")

    output = {"panel_states": len(panel), "incoming_edges": inverse_count,
              "cutoff": cutoff, "progression_checks": progression_checks,
              "outside_panel_targets_retained": outside_targets,
              "low_core_checks": low_checks,
              "adjacent_overlap_checks": compatibility_checks,
              "outward_high_return_family": family_one,
              "inward_high_return_family": family_two,
              "phase_five_three_step_family": phase_five,
              "one_step_intervals": intervals}
    outdir = Path(__file__).resolve().parent / "output"
    outdir.mkdir(exist_ok=True)
    (outdir / "probe_results.json").write_text(
        json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: value for key, value in output.items()
                      if isinstance(value, int)}, indent=2))
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
