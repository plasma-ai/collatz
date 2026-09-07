#!/usr/bin/env python3
"""Finite checks supporting the author-recorded pair-rigidity proof.

The proof of the all-start, infinite-word conclusion is on the route page.
This driver checks exact ceiling/certificate arithmetic, selector branches
on actual toll residues, complete small-modulus periods containing double
failures, both tie choices on designed schedules, carry and finite suffix
clearance computations, and seed floors on directly realized prefixes.

Default: 40 blocks at six starts, six complete residue periods, the retained
pair probe, and seven required failing mutations. --quick: 24 blocks at three
starts and five smaller complete periods; the same mutation controls. Expect
the full run to take a few minutes or less. No cached output is consumed.
All mathematical comparisons use integers or Fraction; checks survive -O.
Requires the repository's shared tools.Checker. Exit 0 means all named checks
in this finite scope passed, never that computation proves the theorem.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys

REPO = next(p for p in Path(__file__).resolve().parents
            if (p / "tools/tools/core/harness.py").is_file())
sys.path.insert(0, str(REPO / "tools"))
from tools import Checker  # noqa: E402

MUTATIONS = {
    "drop_sign_site": "toll residue",
    "inverse_direction": "toll residue",
    "modulus_plus_one": "toll residue",
    "selector_base_only": "selector rule",
    "ceiling_floor": "ceiling definition",
    "carry_drop": "prefix carry deficit",
    "clearance_plus_one": "suffix clearance",
}


class EvidenceFailure(Exception):
    """A mathematical check failed; the caller must return nonzero."""


class Evidence:
    def __init__(self, mutation=None):
        self.checker = Checker(quiet=True)
        self.mutation = mutation

    def require(self, name, ok, detail=""):
        if not self.checker.check(name, bool(ok), detail):
            print(f"FAILED CHECK [{name}] {detail}", flush=True)
            raise EvidenceFailure(name)

    def ceiling(self, numerator, denominator):
        q = numerator // denominator if self.mutation == "ceiling_floor" else -(-numerator // denominator)
        self.require("ceiling definition", denominator * (q - 1) < numerator <= denominator * q)
        return q

    def toll(self, d, g, e):
        exponent = g + e + (self.mutation == "modulus_plus_one")
        modulus = 1 << exponent
        inverse = pow(3, d if self.mutation == "inverse_direction" else -d, modulus)
        offset = -(1 << g) if self.mutation == "drop_sign_site" else 1 - (1 << g)
        r = (inverse * offset) % modulus
        true_modulus = 1 << (g + e)
        self.require("toll residue", 0 < r < true_modulus and r % 2 == 1
                     and (pow(3, d, true_modulus) * r + (1 << g) - 1) % true_modulus == 0,
                     f"d={d}, g={g}, e={e}")
        return r

    def select(self, d, G, e, j, last=False):
        residues = [self.toll(d, g, e) for g in (G, G + 1)]
        good = [k for k, r in enumerate(residues) if r >= 1 << (G + k + j)]
        chosen = good[-1 if last else 0] if good else 0
        if self.mutation == "selector_base_only":
            chosen = 0
        expected = (good[-1 if last else 0] if good else 0)
        self.require("selector rule", chosen == expected,
                     f"d={d}, G={G}, e={e}, j={j}, good={good}, chosen={chosen}")
        return G + chosen, residues[chosen], bool(good)


def certificates(ev):
    for a, b, relation in ((2, 3, ">"), (5, 8, "<"), (12, 19, ">"), (29, 46, "<")):
        ev.require("logarithm certificate", (3 ** a > 2 ** b) if relation == ">" else (3 ** a < 2 ** b))
    ev.require("subcritical onset certificate", 6 ** 11 > 7 * 5 ** 11)
    ev.require("positive deficit margin", F(12, 25) - (5 * F(46, 29) - F(15, 2)) == F(71, 1450))
    lower = lambda i, d: F(5 * d, 12) * (F(6, 5) ** i - 1) - F(27 * i, 10) - d - 1
    ev.require("onset lower bound", lower(11, 24) > F(53, 10))
    ev.require("onset increment", lower(12, 24) - lower(11, 24) > F(113, 10))
    # Exercise all small ceiling residue classes, not only one orbit of d.
    for d in range(24, 2025):
        e = ev.ceiling(6 * d, 5)
        G = ev.ceiling(3 * d, 10)
        j = ev.ceiling(3 * e, 20)
        f = ev.ceiling(6 * e, 5)
        j_next = ev.ceiling(3 * f, 20)
        s = e - d
        ev.require("determinant window", 1 <= j < G and G + j + 1 <= e)
        ev.require("cofactor size contradiction", pow(3, s) > 1 << j)
        ev.require("no wrap power bound", pow(3, s) * (1 << j_next) < 1 << (G + 1 + e))
        ev.require("first block contraction", 2 * (d + G + 2) <= 3 * d)
    print("Certificates and ceiling bounds: d=24..2024 checked.", flush=True)


def selector_cases(ev):
    # Alternative completions, deliberately off the designed shape, exercise
    # all selector faces. Find them by an exact, fixed, small search.
    faces = set()
    witnesses = {}
    expected_witnesses = {
        (True, True): (1, 2, 5, 1),
        (True, False): (1, 2, 5, 4),
        (False, True): (1, 3, 5, 4),
        (False, False): (2, 2, 6, 5),
    }
    for d in range(1, 41):
        for G in range(2, 6):
            for e in range(5, 13):
                for j in range(1, e):
                    raw = [pow(3, -d, 1 << (g + e)) * (1 - (1 << g)) % (1 << (g + e))
                           for g in (G, G + 1)]
                    face = tuple(raw[k] >= 1 << (G + k + j) for k in (0, 1))
                    if face in faces:
                        continue
                    ev.require("selector witness", (d, G, e, j) == expected_witnesses[face])
                    for last in (False, True):
                        g, r, saturated = ev.select(d, G, e, j, last)
                        ev.require("selector result", saturated == any(face)
                                   and (not saturated or r >= 1 << (g + j)))
                    faces.add(face)
                    witnesses[str(face)] = (d, G, e, j)
                    if len(faces) == 4:
                        print(f"Selector faces: {witnesses}", flush=True)
                        return
    ev.require("all selector faces", len(faces) == 4)


def prefix_check(ev, rows, i):
    # Derive the full prefix carry letter by letter, independently of the
    # block update used by schedules(); then realize it by direct T iteration.
    bits = []
    for row in rows[:i + 1]:
        bits.extend([1] * row["d"])
        bits.extend([0] * row["g"])
    bits.extend([1] * rows[i]["e"])
    row = rows[i]
    C = O = 0
    C_at = O_at = None
    for n, bit in enumerate(bits):
        if n == row["t"]:
            C_at, O_at = C, O
        C = (3 * C + (1 << n)) if bit else C
        O += bit
    n = len(bits)
    M = (-C * pow(3, -O, 1 << n)) % (1 << n)
    ev.require("positive prefix representative", M > 0 and M % 2 == 1)
    ev.require("independent prefix carry", C_at == row["C"] and O_at == row["O"])
    actual_delta = (pow(3, O_at) + C_at).bit_length() - 1 - row["t"] - row["d"]
    ev.require("prefix carry deficit", row["delta"] == actual_delta, f"block={i}")
    x = M
    anchor_x = next_x = None
    for k, bit in enumerate(bits):
        if k == row["t"]:
            anchor_x = x
        if k == row["t"] + row["d"] + row["g"]:
            next_x = x
        ev.require("direct prefix realization", x % 2 == bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    H, rem = divmod(anchor_x + 1, 1 << row["d"])
    ev.require("exact first depth", rem == 0 and H > 0 and H % 2 == 1)
    ev.require("next forced depth", (next_x + 1) % (1 << row["e"]) == 0)
    H_next = (next_x + 1) >> row["e"]
    ev.require("positive toll identity", (H_next << (row["g"] + row["e"]))
               == pow(3, row["d"]) * H + (1 << row["g"]) - 1)
    ev.require("nonnegative lift", H >= row["r"] and (H - row["r"]) % (1 << (row["g"] + row["e"])) == 0)
    ev.require("whole prefix seed lift", row["P3"] * M + C_at + (1 << row["t"])
               == H << (row["t"] + row["d"]))
    if row["hat"] >= 0:
        exponent = row["rho"] - actual_delta - 2
        ev.require("finite prefix deficit criterion", M + 1 >= (1 << exponent) if exponent >= 0 else True)


def schedules(ev, quick):
    starts = (24, 25, 100) if quick else (24, 25, 30, 37, 40, 100)
    blocks = 24 if quick else 40
    offsets = set()
    for d0 in starts:
        for last in (False, True):
            rows = []
            d, t, O, C, P3 = d0, 0, 0, 0, 1
            for i in range(blocks):
                e = ev.ceiling(6 * d, 5)
                G = ev.ceiling(3 * d, 10)
                j = ev.ceiling(3 * e, 20)
                g, r, saturated = ev.select(d, G, e, j, last)
                rho = r.bit_length() - 1
                hat = P3.bit_length() - 1 - t - d
                delta = (P3 + C).bit_length() - 1 - t - d
                if ev.mutation == "carry_drop":
                    delta = hat
                q = 3 * e - 2 * g + (ev.mutation == "clearance_plus_one")
                row = dict(d=d, e=e, g=g, j=j, t=t, O=O, C=C, P3=P3,
                           r=r, rho=rho, hat=hat, delta=delta, q=q, saturated=saturated)
                rows.append(row)
                offsets.add(delta - hat)
                ev.require("pair saturation", i == 0 or saturated or rows[-2]["saturated"])
                ev.require("carry bound", 0 <= C < 2 * P3 and 0 <= delta - hat <= 2)
                ev.require("upper deficit", 58 * hat <= 25 * d)
                if i >= 11:
                    ev.require("subcritical tail", hat >= 0)
                    if saturated:
                        ev.require("saturated deficit margin", 1450 * (rho - delta + 2) >= 71 * d)
                local_three = pow(3, d)
                ev.require("uniform contraction", (1 << (d + g + 1)) < local_three)
                ev.require("DIV prefix floor", P3 >= (1 << (t + i)))
                C = local_three * C + (1 << t) * (local_three - (1 << d))
                P3 *= local_three
                t += d + g
                O += d
                d = e
            scores = [3 * row["d"] - 2 * row["t"] for row in rows]
            maximum = scores[-1]
            for i in range(len(rows) - 2, -1, -1):
                row = rows[i]
                clearance = max(0, maximum + 2 * (row["t"] + row["d"]))
                ev.require("suffix clearance", row["q"] == clearance, f"d0={d0}, i={i}")
                ev.require("decreasing anchor scores", scores[i] > maximum)
                ev.require("H1 clearance growth bound", 5 * clearance >= 15 * row["d"] - 19 > 0)
                maximum = max(maximum, scores[i])
            samples = (0, 2, 11, 20) if d0 == 25 else (0, 2, 11)
            for i in samples:
                prefix_check(ev, rows, i)
            if d0 == 25:
                witness = rows[20]
                ev.require("carry offset witness", (witness["d"], witness["O"], witness["delta"] - witness["hat"])
                           == (1014, 4908, 2))
            print(f"Schedule d0={d0}, tie={'last' if last else 'first'}: {blocks} blocks and {len(samples)} realized prefixes checked.", flush=True)
    ev.require("carry offset two exercised", 2 in offsets, f"offsets={sorted(offsets)}")


def full_periods(ev, quick):
    fixtures = ((2, 4, 1), (3, 6, 2), (4, 8, 3), (5, 10, 4), (4, 14, 3))
    if not quick:
        fixtures += ((5, 15, 3),)
    for G, e, j in fixtures:
        kappa = G + 1 + e
        modulus = 1 << kappa
        period = 1 << (kappa - 2)
        inverse_step = pow(3, -1, modulus)
        forward = inverse = 1
        hits = []
        for d in range(1, period + 1):
            forward = (forward * 3) % modulus
            inverse = (inverse * inverse_step) % modulus
            u = (-inverse) % modulus
            # Derive each toll from the inverse, and certify using a forward
            # power maintained in a separate recurrence.
            r1 = (inverse * (1 - (1 << G))) % (modulus >> 1)
            r2 = (inverse * (1 - (1 << (G + 1)))) % modulus
            ev.require("period inverse", forward * inverse % modulus == 1
                       and (d == period or forward != 1))
            ev.require("period toll", (forward * r1 + (1 << G) - 1) % (modulus >> 1) == 0
                       and (forward * r2 + (1 << (G + 1)) - 1) % modulus == 0)
            fails = r1 < 1 << (G + j) and r2 < 1 << (G + 1 + j)
            ev.require("double failure iff", fails == (u < 1 << j))
            if fails:
                ev.require("forced factorization", r1 == u * ((1 << G) - 1)
                           and r2 == u * ((1 << (G + 1)) - 1))
                ev.require("pure form", (u * pow(3, d, modulus) + 1) % modulus == 0)
                hits.append((d, u))
        ev.require("full period return", forward == inverse == 1)
        expected = {a for a in range(1, 1 << j) if a % 8 in (5, 7)}
        ev.require("full period exact hits", len(hits) == len(expected) and {u for _, u in hits} == expected)
        if (G, e, j) == (5, 10, 4):
            ev.require("short spacing witness", (756, 15) in hits and (757, 5) in hits)
        print(f"Full period G={G}, e={e}, j={j}, size={period}: hits={hits}", flush=True)


def mutation_controls(ev):
    optimized = ["-O"] if sys.flags.optimize else []
    for mutation, guard in MUTATIONS.items():
        run = subprocess.run([sys.executable, *optimized, str(Path(__file__).resolve()),
                              "--quick", "--mutation", mutation],
                             capture_output=True, text=True, timeout=60)
        ev.require("mutation rejected", run.returncode == 1 and f"FAILED CHECK [{guard}]" in run.stdout
                   and "Traceback" not in run.stderr, f"{mutation}: rc={run.returncode}\n{run.stdout[-700:]}\n{run.stderr[-700:]}")
        print(f"Mutation {mutation}: rejected by {guard}.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--mutation", choices=MUTATIONS)
    args = parser.parse_args()
    ev = Evidence(args.mutation)
    try:
        certificates(ev)
        selector_cases(ev)
        schedules(ev, args.quick)
        full_periods(ev, args.quick)
        if args.mutation is None:
            optimized = ["-O"] if sys.flags.optimize else []
            legacy = subprocess.run([sys.executable, *optimized, str(Path(__file__).with_name("pair_rigidity_probe.py"))],
                                    capture_output=True, text=True, timeout=60)
            ev.require("retained pair probe", legacy.returncode == 0
                       and "RESULT GREEN pair_rigidity_probe" in legacy.stdout,
                       legacy.stdout[-1000:] + legacy.stderr[-1000:])
            mutation_controls(ev)
    except EvidenceFailure:
        return ev.checker.finish()
    return ev.checker.finish()


if __name__ == "__main__":
    sys.exit(main())
